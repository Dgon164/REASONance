"""
THE SANDBOX LOOP (first pass, 2026-12-12)

    python3 loop.py <engine file> <session file> <out folder> [--budget SECONDS] [--state FOLDER]

The loop joins three things: the world (world.py), the sensors
(sensors.py) and the engine. The engine file is loaded as it is. It
must have Engine.step() and Engine.finish() (v6.18s or later).

One tick
--------
  1. the world takes one step (the motor word of the tick before moves the car)
  2. the hand acts (the session says what and when)
  3. the sensors take the tick: the camera slot, then the motor slot
  4. the engine takes the tick, one frame at a time (Engine.perceive, Engine.step)
(The engine has no output in this pass. When it has one, step 1 is
the place where the world reads it.)
If the engine stops with an error, the loop stops there. It writes
what the store holds up to that frame, and the error.

What this file reads from the engine, and why
---------------------------------------------
Before each frame, the loop copies engine.expected: the frame that
each root expects now. The engine writes over engine.expected at every
frame, so the copy is the only way to show it later. The copy goes to
the screen page. Nothing goes back into the engine.
After the run, everything else is a query of the store.

A run in pieces
---------------
One shell call on yggdrasil stops at 180 seconds. With --budget, the
loop saves the whole state after a tick when the budget is used
(engine, world, the tick records), and stops with exit code 3. The
same command then goes on from that tick. Engine.finish() is called
once, at the end. A run in pieces gives the same store as a run in
one piece (checked on the session "check").

  [Claude's]  the order in a tick
  [Claude's]  the copy of engine.expected
  [Claude's]  the run in pieces
  [Claude's]  no limit is set here. The session gives the number of ticks.
"""

import base64
import importlib.util
import json
import os
import pickle
import resource
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.setrecursionlimit(100000)

import sensors                                   # noqa: E402
from world import World, W, H, COLOURS, STEP     # noqa: E402

TO_TEXT = bytes.maketrans(b'\x00\x01', b'01')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod                      # so that a saved state can be read again
    spec.loader.exec_module(mod)
    return mod


def as_int(bits):
    return int(bytes(bits).translate(TO_TEXT), 2) if bits else 0


def pack(bits):
    """One element per bit -> 8 bits per byte, first bit high, as base64 text."""
    n = len(bits)
    return base64.b64encode(as_int(bits).to_bytes(n // 8, 'big')).decode()


def ones(x):
    return x.bit_count() if hasattr(x, 'bit_count') else bin(x).count('1')


def one_tick(de, engine, world, acts, t):
    """Steps 1 to 4 for tick t. Returns the record of the tick for the screen page."""
    F = de.FRAME
    said = []
    if t > 0:
        world.step()
    for a in acts.get(t, []):
        said.append(world.act(a))
    bits = sensors.tick_bits(world, F)
    rec = dict(world.snapshot(), tick=t, acts=said)
    expected = {}
    t0 = time.perf_counter()
    for f, frame in enumerate(engine.perceive(bits)):
        # the copy for the screen page: what each root expects for this frame
        for hid, (span, pred, due) in engine.expected.items():
            if span.start == frame.span.start:
                expected.setdefault(hid, {})[f] = (pred, len(due))
        engine.step(frame)
    rec['seconds'] = round(time.perf_counter() - t0, 4)

    cam = sensors.CAMERA_FRAMES * F
    exp = {}
    for hid, frames in expected.items():
        buf = bytearray(len(bits))
        have, absent, extra, due = [], [], [], []
        for f in range(sensors.TICK_FRAMES):
            if f not in frames:
                absent.append(None); extra.append(None); due.append(None)
                continue
            pred, n_due = frames[f]
            have.append(f)
            buf[f * F:(f + 1) * F] = pred
            P, A = as_int(pred), as_int(bits[f * F:(f + 1) * F])
            absent.append(ones(P & ~A)); extra.append(ones(A & ~P)); due.append(n_due)
        exp[hid] = {'camera': pack(buf[:W * H]),
                    'motor': bytes(buf[cam:cam + 8]).translate(TO_TEXT).decode(),
                    'motor_other_ones': sum(buf[cam + 8:]),
                    'frames': have, 'absent': absent, 'extra': extra, 'due': due}
    rec['expected'] = exp
    rec['camera'] = pack(bits[:W * H])
    rec['ones_per_frame'] = [sum(bits[f * F:(f + 1) * F]) for f in range(sensors.TICK_FRAMES)]
    return rec


def place(p, tick_len, F):
    """A position in the stream, in the words of the board. (The engine
    does not have these words. This is for a person who reads the lines.)"""
    t, off = divmod(p, tick_len)
    out = {'tick': t, 'frame': off // F}
    if off < W * H:
        out.update(slot='camera', row=off // W, col=off % W)
    elif off < sensors.CAMERA_FRAMES * F:
        out.update(slot='camera fill')
    else:
        out.update(slot='motor', bit=off - sensors.CAMERA_FRAMES * F)
    return out


def short(de, s):
    if s.op == 'const':
        return 'const %d' % s.params['bit']
    if s.op == 'point':
        return 'point, %d points' % len(s.params['at'])
    if s.op == 'period':
        m = s.params['motif']
        if isinstance(m, str):
            return 'period of %d bits, %d ones in the motif' % (len(m), m.count('1'))
        return 'period, motif is a structure'
    return s.op


def main(argv):
    engine_path, session_path, out = argv[0], argv[1], argv[2]
    budget = float(argv[argv.index('--budget') + 1]) if '--budget' in argv else None
    state_dir = argv[argv.index('--state') + 1] if '--state' in argv else out
    os.makedirs(out, exist_ok=True)
    os.makedirs(state_dir, exist_ok=True)
    call_start = time.perf_counter()

    de = load(engine_path, 'engine_file')
    session = load(session_path, 'session_file')
    F = de.FRAME
    sensors.set_camera_slot(getattr(session, 'CAMERA_SLOT_FRAMES', 40))
    tick_len = sensors.TICK_FRAMES * F
    state_file = os.path.join(state_dir, 'state_%s.pkl' % session.NAME)

    if os.path.exists(state_file) and os.path.getsize(state_file) > 0:
        with open(state_file, 'rb') as f:
            S = pickle.load(f)
        assert S['session'] == session.NAME and S['engine_file'] == os.path.basename(engine_path)
    else:
        world = World()
        session.setup(world)
        S = {'session': session.NAME, 'engine_file': os.path.basename(engine_path),
             'engine': de.Engine(), 'world': world, 'done': [], 'next_tick': 0,
             'pieces': 0, 'peak_kb': 0}
    engine, world, done = S['engine'], S['world'], S['done']
    S['pieces'] += 1

    error = None
    for t in range(S['next_tick'], session.TICKS):
        try:
            done.append(one_tick(de, engine, world, session.ACTS, t))
        except Exception:
            # The engine stopped with an error. That is a result. What the
            # store holds up to that frame is still written out below.
            error = {'tick': t, 'frame_in_tick': len(engine.frames) - 1 - t * sensors.TICK_FRAMES,
                     'frames_taken': len(engine.frames), 'trace': traceback.format_exc()}
            print('THE ENGINE STOPPED WITH AN ERROR in tick %d, frame %d of the tick' % (t, error['frame_in_tick']))
            break
        S['next_tick'] = t + 1
        print('tick %d done, %.2f s' % (t, done[-1]['seconds']), flush=True)
        if budget is not None and S['next_tick'] < session.TICKS and time.perf_counter() - call_start > budget:
            S['peak_kb'] = max(S['peak_kb'], resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
            with open(state_file, 'wb') as f:
                pickle.dump(S, f, protocol=pickle.HIGHEST_PROTOCOL)
            print('PAUSED after tick %d of %d (piece %d, %.0f seconds in this call)'
                  % (t, session.TICKS, S['pieces'], time.perf_counter() - call_start))
            sys.exit(3)

    if error is None:
        engine.finish()
    seconds = sum(c['seconds'] for c in done)
    t0 = time.perf_counter()
    ok, total = engine.rebuild()
    rebuild_seconds = time.perf_counter() - t0
    st = engine.store

    # ---------------- queries of the store ----------------
    lines = []                                    # every line, as the engine wrote it
    for name, recs in st.records.items():
        for r in recs:
            lines.append({'name': name, 'kind': r.kind, 'index': r.index, 'target': r.target})
    kinds_total = {}
    for l in lines:
        kinds_total[l['kind']] = kinds_total.get(l['kind'], 0) + 1

    per_tick = [dict() for _ in range(session.TICKS)]
    taken = {}                                    # frame start -> what happened to the frame
    for l in lines:
        if l['kind'] == 'PROMOTED_TO_CHANNEL':    # the engine writes index 0 on this line
            continue
        t = min(l['index'] // tick_len, session.TICKS - 1)
        per_tick[t][l['kind']] = per_tick[t].get(l['kind'], 0) + 1
        if l['kind'] in ('BREAK', 'OBSERVED_UNKNOWN', 'PROPOSED'):
            taken.setdefault(l['index'], set()).add(l['kind'])
    bench = {}
    for what, sp in st.bench:
        bench[sp[0]] = bench.get(sp[0], 0) + 1

    moved, spans = [[] for _ in range(session.TICKS)], [[] for _ in range(session.TICKS)]
    for l in lines:
        if l['kind'] == 'CAME_MOVED':
            tg = l['target']
            a, b = place(tg['expected_at'], tick_len, F), place(tg['came_at'], tick_len, F)
            row = {'channel': l['name'], 'root': st.channel_root.get(l['name']), 'due': tg['due'],
                   'moved_by_bits': tg['moved_by'], 'expected': a, 'came': b}
            if a.get('slot') == 'camera' and b.get('slot') == 'camera':
                row['rows'] = b['row'] - a['row']; row['cols'] = b['col'] - a['col']
            moved[min(l['index'] // tick_len, session.TICKS - 1)].append(row)
        if l['kind'] == 'UNOBSERVED_SPAN':
            tg = l['target']
            a, b = place(tg['start'], tick_len, F), place(tg['end'], tick_len, F)
            spans[min(l['index'] // tick_len, session.TICKS - 1)].append(
                {'channel': l['name'], 'root': st.channel_root.get(l['name']), 'steps': tg['steps'],
                 'from_tick': a['tick'], 'to_tick': b['tick'], 'frame': a['frame'], 'to_frame': b['frame']})

    for c in done:
        t = c['tick']
        base = t * tick_len
        status = []
        for f in range(sensors.TICK_FRAMES):
            s = base + f * F
            k = taken.get(s, set())
            if 'OBSERVED_UNKNOWN' in k:
                status.append('channel')                  # a root took the break and wrote a channel
            elif s in bench:
                status.append('bench')                    # a break that no root explained
            elif 'PROPOSED' in k:
                status.append('node')                     # focus ran and made a node
            elif 'BREAK' in k:
                status.append('break')
            else:
                status.append('closed')                   # a root rebuilt the frame
        c['frame_status'] = status
        c['bench_per_frame'] = [bench.get(base + f * F, 0) for f in range(sensors.TICK_FRAMES)]
        c['lines'] = per_tick[t]
        c['moved'] = moved[t]
        c['spans'] = spans[t]

    nodes = {}
    for hid, h in st.hypotheses.items():
        nodes[hid] = {'what': short(de, h.structure), 'status': h.status,
                      'evidence_frames': len(h.evidence), 'breaks': len(h.ledger.breaks),
                      'confirmations': h.ledger.confirmations, 'channels': len(h.channels),
                      'characters': de.description_length(h.structure),
                      'first_evidence': place(h.evidence[0].start, tick_len, F) if h.evidence else None}
    by_status = {}
    for n in nodes.values():
        by_status[n['status']] = by_status.get(n['status'], 0) + 1
    by_kind, by_op = {}, {}
    for ch in st.channels.values():
        by_kind[ch.kind] = by_kind.get(ch.kind, 0) + 1
        by_op[ch.mechanism.op] = by_op.get(ch.mechanism.op, 0) + 1
    due_groups = []
    for (hid, sig), g in st.root_groups.items():
        if g['det'] is None:
            continue
        step = (g['second'] - g['first']) if g['second'] is not None else None
        m = g['channel'].mechanism
        due_groups.append({'root': hid, 'signature': sig[:10], 'places': g['places'],
                           'step_bits': step, 'step_frames': (step / F) if step else None,
                           'off_step': g['off_step'], 'first': place(g['first'], tick_len, F),
                           'last': place(g['last'], tick_len, F), 'op': m.op,
                           'points': len(m.params['at']) if m.op == 'point' else None,
                           'has_ends': de.extent(m, engine.log) is not None})

    roots = {}
    for c in done:
        for hid in c['expected']:
            roots.setdefault(hid, {'what': nodes[hid]['what'], 'first_tick': c['tick']})
    exact = {}
    for c in done:
        for hid, e in c['expected'].items():
            n = sum(1 for a, x in zip(e['absent'], e['extra']) if a == 0 and x == 0)
            exact.setdefault(hid, [0] * session.TICKS)[c['tick']] = n
    S['peak_kb'] = max(S['peak_kb'], resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    summary = {
        'session': session.NAME, 'engine_file': os.path.basename(engine_path),
        'stopped_by_error': error,
        'ticks': session.TICKS, 'ticks_done': len(done), 'frames': len(engine.frames), 'bits': total,
        'frame_bits': F, 'tick_frames': sensors.TICK_FRAMES, 'camera_slot_frames': sensors.CAMERA_FRAMES,
        'pieces': S['pieces'],
        'seconds_in_the_engine': round(seconds, 2),
        'seconds_rebuild_check': round(rebuild_seconds, 2),
        'ms_per_frame': round(1000 * seconds / max(1, len(engine.frames)), 3),
        'ms_per_tick_first_10': round(1000 * sum(c['seconds'] for c in done[:10]) / max(1, len(done[:10])), 1),
        'ms_per_tick_last_10': round(1000 * sum(c['seconds'] for c in done[-10:]) / max(1, len(done[-10:])), 1),
        'peak_memory_mb': round(S['peak_kb'] / 1024, 1),
        'python': sys.version.split()[0],
        'bits_rebuilt_exactly': ok, 'frames_rebuilt_exactly': ok // F,
        'nodes_by_status': by_status, 'channels': len(st.channels), 'channels_by_kind': by_kind,
        'channel_mechanisms_by_op': by_op,
        'signatures': len(st.signature_group), 'signatures_promoted': len(st.signature_promoted),
        'held_patterns': len(engine.held_list), 'bench': len(st.bench), 'waiting': len(st.waiting),
        'nav': engine.nav, 'lines_total': len(lines), 'lines_by_kind': kinds_total,
        'expected_exact_by_root': {hid: sum(v) for hid, v in exact.items()},
        'device_use': dict(de.DEVICE_USE),
    }
    meta = {'W': W, 'H': H, 'step': STEP, 'colours': {str(k): v for k, v in COLOURS.items()},
            'camera_frames': sensors.CAMERA_FRAMES, 'roots': roots}

    with open(os.path.join(out, 'run.json'), 'w') as f:
        json.dump({'summary': summary, 'meta': meta, 'ticks': done}, f, default=str)
    with open(os.path.join(out, 'summary.json'), 'w') as f:
        json.dump({'summary': summary, 'nodes': nodes, 'due_groups': due_groups,
                   'expected_exact_by_root_by_tick': exact,
                   'seconds_per_tick': [c['seconds'] for c in done]}, f, indent=1, default=str)
    with open(os.path.join(out, 'lines.json'), 'w') as f:
        json.dump(lines, f, default=str)
    if os.path.exists(state_file):
        open(state_file, 'wb').close()            # the saved state is emptied (a delete is not allowed in the folder)
    print(json.dumps(summary, indent=1, default=str))


if __name__ == '__main__':
    main(sys.argv[1:])
