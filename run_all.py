# run_all.py -- Claude's runner. It does not change the engine file.
# It runs every specimen of one engine file, and every picture of a
# picture file, each in its own process, on all cores of the machine.
#
# usage:
#   python3 run_all.py <engine file> <out folder> [--pictures <picture file>] [--only name,name] [--workers N]
#
# One record per specimen is written to <out folder>/<name>.json.
# compare:  python3 run_all.py --compare <folder A> <folder B>
#   says for each record if the two are equal (every field but the seconds).
import sys, os, json, time, importlib.util
from collections import Counter
from concurrent.futures import ProcessPoolExecutor


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run_one(engine_file, source_file, name, out_dir):
    d = load('engine_under_run', engine_file)
    specimens = d.SPECIMENS if source_file is None else load('specimen_source', source_file).SPECIMENS
    # counts of calls only; no data is read
    windows, tally = Counter(), Counter()
    inner = d.detect_structure

    def counted(bits, start, depth=0):
        if depth == 0 and len(bits) > d.FRAME:
            windows[(start, len(bits))] += 1
        return inner(bits, start, depth)
    d.detect_structure = counted
    inner_new = d.Engine.new_hypothesis

    def counted_new(self, structure, evidence):
        before = len(self.store.hypotheses)
        hid = inner_new(self, structure, evidence)
        tally['new_hypothesis calls'] += 1
        if len(self.store.hypotheses) == before:
            tally['given back a standing node'] += 1
        return hid
    d.Engine.new_hypothesis = counted_new
    if hasattr(d, 'find_moved_part'):
        inner_find = d.find_moved_part

        def counted_find(engine, R, span):
            tally['finder calls'] += 1
            X = inner_find(engine, R, span)
            if X is not None:
                tally['finder hits'] += 1
            return X
        d.find_moved_part = counted_find

    e = d.Engine()
    t0 = time.time()
    try:
        tree, waiting = e.run(specimens[name]())
        crash = None
    except Exception as ex:
        tree, waiting, crash = [], [], repr(ex)
    try:
        ok, total = e.rebuild()
    except Exception as ex:
        ok, total, crash = -1, len(e.log.bits), (crash or '') + ' rebuild: ' + repr(ex)
    seconds = round(time.time() - t0, 2)
    st = e.store
    kinds = Counter(r.kind for recs in st.records.values() for r in recs)
    sigs = {}
    for c in st.channels.values():
        sigs.setdefault(c.signature, len(sigs))
    owner = {c.id: h.id for h in st.hypotheses.values() for c in h.channels}
    held = [h.structure for h in st.hypotheses.values()] + [c.mechanism for c in st.channels.values()]
    part = getattr(d.Status, 'PART', None)
    rep = {
        'bits': total, 'rebuilt': ok, 'crash': crash,
        'hypotheses': [{'id': h.id, 'structure': d.short(h.structure), 'status': h.status, 'conf': h.ledger.confirmations,
                        'breaks': len(h.ledger.breaks), 'chars': d.description_length(h.structure), 'parent': h.parent_id,
                        'evidence_frames': sorted({sp.start // d.FRAME for sp in h.evidence}), 'evidence_entries': len(h.evidence),
                        'written': json.dumps(d.serialize(h.structure), sort_keys=True),
                        'channels': [c.id for c in h.channels]} for h in st.hypotheses.values()],
        'channels': [{'id': c.id, 'on': owner.get(c.id), 'kind': c.kind, 'count': c.observed_count,
                      'mechanism': d.short(c.mechanism), 'chars': d.description_length(c.mechanism),
                      'frame': c.span.start // d.FRAME, 'signature_no': sigs[c.signature]} for c in st.channels.values()],
        'unknowns_minted': len(st.placeholders),
        'unknowns_resolved': sum(1 for p in st.placeholders.values() if p.status == 'RESOLVED'),
        'register': waiting,
        'bench': len(st.bench), 'lineage': [list(x) for x in st.lineage],
        'records': dict(sorted(kinds.items())),
        'record_lines': [[n, r.kind, r.index, str(r.target)[:300]] for n, recs in st.records.items() for r in recs
                         if r.kind not in ('PROPOSED', 'PLACEHOLDER')],
        'navigation': dict(e.nav), 'tally': dict(sorted(tally.items())),
        'wide_windows': sorted(([list(k), v] for k, v in windows.items())),
        'stored_characters': sum(d.description_length(h.structure) for h in st.hypotheses.values() if h.status != d.Status.RETIRED)
                             + sum(d.description_length(c.mechanism) for c in st.channels.values()),
        'parts': sum(1 for h in st.hypotheses.values() if part is not None and h.status == part),
        'devices_used': dict(getattr(d, 'DEVICE_USE', {})),      # which version did the timed job (not part of the record)
        'seconds': seconds}
    with open(os.path.join(out_dir, name + '.json'), 'w') as f:
        json.dump(rep, f, indent=1, default=str)
    return name, seconds, ok, total, crash


def compare(a, b):
    names = sorted(set(os.listdir(a)) & set(os.listdir(b)))
    names = [n for n in names if n.endswith('.json')]
    equal = 0
    for n in names:
        x, y = json.load(open(os.path.join(a, n))), json.load(open(os.path.join(b, n)))
        sx, sy = x.pop('seconds'), y.pop('seconds')
        x.pop('devices_used', None), y.pop('devices_used', None)
        same = x == y
        equal += same
        diff = '' if same else '   DIFFERENT in: ' + ', '.join(k for k in x if x.get(k) != y.get(k))
        print('%-24s %s   %8.2f s -> %7.2f s%s' % (n[:-5], 'equal' if same else 'NOT EQUAL', sx, sy, diff))
    only = sorted((set(os.listdir(a)) ^ set(os.listdir(b))))
    print('%d of %d records equal (every field but the seconds and the device).%s'
          % (equal, len(names), (' In one folder only: %s' % only) if only else ''))


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--compare':
        compare(args[1], args[2])
        sys.exit(0)
    engine_file, out_dir = os.path.abspath(args[0]), os.path.abspath(args[1])
    rest = args[2:]
    pictures = only = None
    workers = os.cpu_count()
    while rest:
        flag = rest.pop(0)
        if flag == '--pictures':
            pictures = os.path.abspath(rest.pop(0))
        elif flag == '--only':
            only = rest.pop(0).split(',')
        elif flag == '--workers':
            workers = int(rest.pop(0))
    os.makedirs(out_dir, exist_ok=True)
    jobs = [(engine_file, None, n, out_dir) for n in load('engine_names', engine_file).SPECIMENS]
    if pictures:
        jobs += [(engine_file, pictures, n, out_dir) for n in load('picture_names', pictures).SPECIMENS]
    if only:
        jobs = [j for j in jobs if j[2] in only]
    # the device choice: look up the time table of this hardware; measure it when it is not there
    if hasattr(load('engine_check', engine_file), 'hardware_signature') and not os.environ.get('DE_DEVICE'):
        tt_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'time_table.py')
        if os.path.exists(tt_file):
            key, status, table = load('time_table', tt_file).ensure(engine_file)
            print('time table for this hardware (%s): %s' % (key, status), flush=True)
            os.environ['DE_TABLE_KEY'] = key          # handed down to the workers
    t0 = time.time()
    used = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(run_one, *j) for j in jobs]
        for f in futures:
            name, seconds, ok, total, crash = f.result()
            print('%-24s %7.2f s   rebuilt %6d of %6d%s' % (name, seconds, ok, total, ('   CRASH ' + crash) if crash else ''), flush=True)
            try:
                for dev, k in json.load(open(os.path.join(out_dir, name + '.json'))).get('devices_used', {}).items():
                    used[dev] = used.get(dev, 0) + k
            except Exception:
                pass
    print('%d records, %d workers, %.1f s on the clock%s' % (len(jobs), workers, time.time() - t0,
          ('   jobs by version: %s' % used) if used else ''))
