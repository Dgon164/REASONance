# time_table.py -- Claude's. The time table for the device choice.
#
# Turtle, 12-09: "have gpu time tables and just choose gpu or cpu
# depending on which job is faster" and "lock the hardware specks and
# have a lookup. if it detects something has changed or is on a
# different machine with different hardware reference or retest."
#
# usage:
#   python time_table.py <engine file>            look up this hardware; measure only if it has no table
#   python time_table.py <engine file> --retest   measure again
#   python time_table.py <engine file> --show     print every table in the file
#
# The file time_table.json sits beside the engine file. It holds one
# table for each hardware signature it has seen. The engine reads it.
#
# The measured job: the lags of every layer of one window. It is timed
# on windows with no structure, of 1 to 16 frames. Before a version is
# timed, its answer is compared with the plain version on three kinds of
# window. A version with a different answer gets no time and is never
# chosen.
import sys, os, json, time, random, importlib.util

LENGTHS = [1, 2, 3, 4, 5, 8, 9, 16]        # window lengths, in frames


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def versions_here(d):
    out = {'cpu': d.all_layer_lags_plain, 'cpu_array': None, 'gpu': None}
    notes = {}
    try:
        import numpy
        out['cpu_array'] = lambda bits: d.all_layer_lags_array(bits, numpy, 2_000_000)
    except Exception as ex:
        notes['cpu_array'] = 'numpy is not on this machine: ' + repr(ex)
    g = d._gpu()
    if g:
        out['gpu'] = lambda bits: d.all_layer_lags_array(bits, g, 200_000_000)
    else:
        notes['gpu'] = 'no GPU that cupy can use was found'
    return out, notes


def measure(d):
    r = random.Random(20261209)
    versions, notes = versions_here(d)
    rows = []
    for frames in LENGTHS:
        n = frames * d.FRAME
        plain_window = bytes(r.getrandbits(1) for _ in range(n))
        a = [r.getrandbits(1) for _ in range(61)]
        b = [r.getrandbits(1) for _ in range(67)]
        k = min(n, 2 * d.FRAME)
        checks = [plain_window,                                         # no structure
                  bytes(n // 2) + plain_window[:n - n // 2],            # zeros, then no structure
                  bytes(a[i % 61] ^ b[i % 67] for i in range(k))]       # two periods
        answers = [d.all_layer_lags_plain(c) for c in checks]
        seconds = {}
        for name, fn in versions.items():
            if fn is None:
                seconds[name] = None
                continue
            try:
                if name != 'cpu':
                    fn(checks[2])                                       # first call: set-up time is not counted
                    if any(fn(c) != ans for c, ans in zip(checks, answers)):
                        notes[name] = 'gave a different answer at %d frames; not used' % frames
                        versions[name] = None
                        seconds[name] = None
                        continue
                best = None
                for _ in range(2):
                    t0 = time.perf_counter()
                    fn(plain_window)
                    dt = time.perf_counter() - t0
                    best = dt if best is None else min(best, dt)
                seconds[name] = round(best, 5)
            except Exception as ex:
                notes[name] = 'stopped with an error at %d frames; not used: %r' % (frames, ex)
                versions[name] = None
                seconds[name] = None
        rows.append({'frames': frames, 'bits': n, 'seconds': seconds})
    # a version that failed at any length is not used at any length
    for name, fn in versions.items():
        if fn is None:
            for row in rows:
                row['seconds'][name] = None
    return rows, notes


def read_file(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return {'what': 'time tables for the device choice of the Difference Engine, one per hardware signature', 'tables': {}}


def ensure(engine_file, retest=False):
    """Look up the table for this hardware. Measure and add it when it is not there."""
    d = load('engine_for_time_table', engine_file)
    sig = d.hardware_signature()
    key = d.table_key(sig)
    data = read_file(d.TIME_TABLE_FILE)
    if key in data['tables'] and not retest:
        return key, 'found', data['tables'][key]
    t0 = time.time()
    rows, notes = measure(d)
    table = {'hardware': sig, 'made': time.strftime('%Y-%m-%d %H:%M:%S'), 'engine_file': os.path.basename(engine_file),
             'seconds_to_measure': round(time.time() - t0, 1), 'notes': notes, 'all_layer_lags': rows}
    data = read_file(d.TIME_TABLE_FILE)              # read again: another start may have written
    data['tables'][key] = table
    with open(d.TIME_TABLE_FILE, 'w') as f:
        json.dump(data, f, indent=1)
    return key, 'measured', table


def show(key, table):
    h = table['hardware']
    gpu = ('%s, %s GB' % (h['gpu']['name'], h['gpu']['memory_gb'])) if h.get('gpu') else 'none'
    print('hardware %s: %s | %s processors | %s GB | GPU: %s | Python %s' %
          (key, h['cpu'], h['logical_processors'], h['memory_gb'], gpu, h['python']))
    print('  made %s, %s s to measure' % (table['made'], table['seconds_to_measure']))
    print('  %7s %8s %12s %12s %12s   chosen' % ('frames', 'bits', 'cpu', 'cpu_array', 'gpu'))
    for row in table['all_layer_lags']:
        s = row['seconds']
        times = {k: v for k, v in s.items() if v is not None}
        cell = lambda k: ('%10.4f s' % s[k]) if s.get(k) is not None else '           -'
        print('  %7d %8d %s %s %s   %s' % (row['frames'], row['bits'], cell('cpu'), cell('cpu_array'), cell('gpu'),
                                           min(times, key=times.get) if times else 'cpu'))
    for name, note in table.get('notes', {}).items():
        print('  note, %s: %s' % (name, note))


if __name__ == '__main__':
    engine_file = os.path.abspath(sys.argv[1])
    if '--show' in sys.argv:
        d = load('engine_for_time_table', engine_file)
        for key, table in read_file(d.TIME_TABLE_FILE)['tables'].items():
            show(key, table)
        sys.exit(0)
    key, status, table = ensure(engine_file, retest='--retest' in sys.argv)
    print('time table for this hardware: %s' % status)
    show(key, table)
