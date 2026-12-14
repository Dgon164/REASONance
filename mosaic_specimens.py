# mosaic_specimens.py -- Claude's. The makers of the two v6.16 specimens, as a file of their
# own, so that an engine file that does not hold them can be run on them. The text of the
# makers is the text in difference_engine_v6_16x.py.
import random
FRAME = 1024


def mosaic_patterns(n, seed):
    """n different 8-bit patterns. The first and the last bit are 1, so each
    pattern has its own shape."""
    r = random.Random(seed)
    return [[1] + [(m >> k) & 1 for k in range(5, -1, -1)] + [1] for m in r.sample(range(64), n)]


def complex_mosaic_bits(frames=100, seed=16):
    """v6.16, as sent: "a 1,024-bit frame containing 15 distinct,
    non-overlapping 8-bit patterns, repeated in a pseudo-random order across
    100 frames".
    [Claude's decisions] Every frame holds all 15 patterns. The 15 places are
    fixed: bit 32, 96, 160, ... of the frame (64 bits apart). The order of
    the patterns is shuffled in every frame. The patterns and the orders
    come from fixed seeds."""
    pats = mosaic_patterns(15, seed)
    r = random.Random(seed + 1)
    out = bytearray(frames * FRAME)
    for f in range(frames):
        order = list(range(15))
        r.shuffle(order)
        for slot, k in enumerate(order):
            at = f * FRAME + 32 + 64 * slot
            out[at:at + 8] = bytes(pats[k])
    return bytes(out)


def many_parts_plan(seed=40):
    """Claude's specimen (v6.16x): more parts than the window and the sample
    hold. 40 different 8-bit patterns. Returns (patterns, [(frame, place in
    the frame, pattern number)])."""
    pats = mosaic_patterns(40, seed)
    r = random.Random(seed + 1)
    singles = [k for k in range(40) for _ in range(5)]
    r.shuffle(singles)
    plan, f = [], 2                                       # frames 0 and 1 are empty
    for k in singles:                                     # 200 frames with one pattern each
        plan.append((f, r.randrange(FRAME - 8), k))
        f += 1
    for _ in range(40):                                   # 40 frames with two different patterns each
        a, b = r.sample(range(40), 2)
        plan.append((f, r.randrange(500), a))
        plan.append((f, 512 + r.randrange(500), b))
        f += 1
    return pats, plan                                     # then 58 empty frames


def many_parts_bits():
    pats, plan = many_parts_plan()
    out = bytearray(300 * FRAME)
    for f, place, k in plan:
        at = f * FRAME + place
        out[at:at + 8] = bytes(pats[k])
    return bytes(out)


SPECIMENS = {'complex_mosaic': lambda: complex_mosaic_bits(), 'many_parts': lambda: many_parts_bits()}
