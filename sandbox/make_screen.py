"""
MAKE THE SCREEN PAGE (first pass, 2026-12-12)

    python3 make_screen.py <run folder> <out file.html>

Reads run.json of one sandbox run and writes one page that shows the
run tick by tick: the board, what the engine expected, where the two
differ, and the lines of the tick. The page needs no network.

This is a view of a finished run. It reads nothing from the stream
that the engine did not get, and it changes nothing.

  [Claude's]  the three views of "what the engine expected":
              nearest   for each frame, the expected frame of the root
                        that differs least from the frame that came
              const 0   the first root (HYP_0)
              HYP_1     the second root (in these runs: the node of the
                        vertical line)
              Every root writes an expected frame. The engine does not
              choose one. "Nearest" is a choice of this page.
"""

import base64
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def unpack(b64, n):
    raw = base64.b64decode(b64)
    return int.from_bytes(raw, 'big'), n


def main(run_dir, out_file):
    run = json.load(open(os.path.join(run_dir, 'run.json')))
    s, meta, T = run['summary'], run['meta'], run['ticks']
    F, TF, CELLS = s['frame_bits'], s['tick_frames'], meta['W'] * meta['H']
    cam_bits = CELLS
    pad = (-cam_bits) % 8
    views = ['HYP_0'] + (['HYP_1'] if 'HYP_1' in meta['roots'] else [])

    ticks = []
    for c in T:
        exp = c['expected']
        # nearest: for each frame the root with the fewest bits that differ
        near_root, near_abs, near_ext = [], [], []
        for f in range(TF):
            best = None
            for hid, e in exp.items():
                if e['absent'][f] is None:
                    continue
                d = e['absent'][f] + e['extra'][f]
                key = (d, int(hid.split('_')[1]))
                if best is None or key < best[0]:
                    best = (key, hid)
            near_root.append(best[1] if best else None)
            near_abs.append(exp[best[1]]['absent'][f] if best else None)
            near_ext.append(exp[best[1]]['extra'][f] if best else None)
        # the nearest picture, put together frame by frame from the pictures of the roots
        ints = {hid: int.from_bytes(base64.b64decode(e['camera']), 'big') for hid, e in exp.items()}
        pic = 0
        for f in range(TF):
            lo, hi = f * F, min((f + 1) * F, cam_bits)
            if lo >= cam_bits or near_root[f] is None:
                continue
            width = hi - lo
            shift = cam_bits - hi
            piece = (ints[near_root[f]] >> shift) & ((1 << width) - 1)
            pic |= piece << shift
        near_cam = base64.b64encode(pic.to_bytes(cam_bits // 8, 'big')).decode()
        motor_f = meta['camera_frames']
        nr = near_root[motor_f]
        v = {'nearest': {'camera': near_cam, 'absent': near_abs, 'extra': near_ext, 'root': near_root,
                         'motor': exp[nr]['motor'] if nr else None,
                         'motor_other_ones': exp[nr]['motor_other_ones'] if nr else None}}
        for hid in views:
            if hid in exp:
                e = exp[hid]
                v[hid] = {'camera': e['camera'], 'absent': e['absent'], 'extra': e['extra'],
                          'motor': e['motor'], 'motor_other_ones': e['motor_other_ones'], 'due': e['due']}
        ticks.append({'tick': c['tick'], 'things': c['things'], 'covered': c['covered'], 'motor': c['motor'],
                      'acts': c['acts'], 'seconds': c['seconds'], 'camera': c['camera'],
                      'ones': c['ones_per_frame'], 'status': c['frame_status'], 'roots': len(exp),
                      'lines': c['lines'], 'moved': c['moved'], 'spans': c['spans'][:40],
                      'spans_n': len(c['spans']), 'views': v})

    data = {'summary': s, 'meta': meta, 'ticks': ticks,
            'view_names': {'nearest': 'the nearest root, frame by frame',
                           'HYP_0': 'HYP_0 (%s)' % meta['roots']['HYP_0']['what'],
                           **({'HYP_1': 'HYP_1 (%s)' % meta['roots']['HYP_1']['what']} if 'HYP_1' in meta['roots'] else {})}}
    template = open(os.path.join(HERE, 'screen_template.html')).read()
    page = template.replace('/*DATA*/null', json.dumps(data, separators=(',', ':'), default=str).replace('</', '<\\/'))
    page = page.replace('<!--TITLE-->', 'Sandbox run "%s"' % s['session'])
    with open(out_file, 'w') as f:
        f.write(page)
    print('written', out_file, len(page), 'characters')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
