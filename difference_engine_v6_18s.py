# ============================================================
# THE DIFFERENCE ENGINE v6.18s -- 2026-12-12
# v6.18s = v6.18x with one change of form:
#   48s [Claude's]: Engine.run() is cut into three subroutines.
#        step(frame)  the work for one frame. It is the body of the
#                     loop of run(), word for word.
#        finish()     the lines that are written when the stream ends.
#        run(bits)    perceive, step for every frame, finish.
#        No rule is changed. A run of a whole stream gives the same
#        store as v6.18x. Reason: a loop that gives the engine one
#        tick at a time must stop between frames and go on later.
#        run() wrote the end-of-stream lines each time it was called.
# (the base, v6.18x -- 2026-12-10:)
# v6.18x = v6.17x + the DEDUCED_SPAN piece sent for v6.18, and "came, moved" in the form of Claude:
#   change 46 (as sent): DEDUCED_SPAN. Consecutive frames that give the
#              same DEDUCED values for a node are written as one line,
#              with the start, the end and the count of steps.
#   47x: "came, moved" against "did not come". No code came for this
#        piece. When a sighting of a signature comes on a node while
#        that signature has an open run of unobserved steps, the
#        pending sighting has come, and the run is closed. If it
#        comes in a frame where it was due and the frame diverged,
#        that frame is taken out of the run and one CAME_MOVED line
#        is written: where it was expected, where it came, the move.
#        The frame is not searched: the break step already gives the
#        signature of what came.
# (the base, v6.17x:)
# v6.17x = v6.16x + the form of Claude for the piece sent for v6.17:
#   45x: UNOBSERVED_SPAN. The overlay of v6.16x stays (the DEDUCED
#        lines, rule 37x, no confirmation added to a node). The
#        UNOBSERVED lines of one sighting are joined into one line.
#        The span closes when the sighting comes as expected, or when
#        the stream ends (as sent). The line holds the start, the end
#        and the count of steps. It is written under the channel that
#        was due at the end of the span.
# (the base, v6.16x:)
# v6.16x = v6.15x + the form of Claude for the pieces sent for v6.16:
#   42x: the overlay of v6.15x. The line on the channel is named
#        UNOBSERVED and holds the two counts (the sent line).
#   42p: pending (Turtle, 12-10: "unobserved means still pending. not
#        failed." and "it does not translate or limit the
#        prediction"). A DETERMINISTIC sighting stays due at every
#        step after its last sighting, not only at the first step. A
#        sighting that comes a whole number of steps later keeps the
#        channel on its step.
#   43x: focus() reads a count of the open unknowns. It does not build
#        a list of them.
#   44x: the specimens complex_mosaic (as sent) and many_parts.
# (the base, v6.15x:)
# v6.15x = v6.14x + the form of Claude for the changes sent for v6.15:
#   38x: the overlay. The DEDUCED lines and rule 37x of v6.14x stay. A
#        miss with a sighting due is also logged DUE_NOT_MET on the
#        channel (the sent line).
#   39x: direct lookups. Tables are kept up to date where a thing is
#        made or changed: the channels and steps of a signature, the
#        due sighting of a node, the holders of a shape, the nodes under
#        a node. evaluate_channels(), the MINT step and deduce() read
#        the tables and do not walk the store. No rule is changed.
#   40x: serial and sample (Turtle, 12-10: "O(1) lookups for direct
#        calls and random selection of other things for reprocessing.
#        so instead of all permutations, we do ab, bc, cd, de"). The
#        secondary loop takes the patterns that came in this frame, the
#        holders of a part minted now, and SAMPLE held patterns at
#        random. The parts tried are the last SERIAL_WINDOW parts and
#        SAMPLE others at random. find_moved_part() the same way. The
#        engine has its own random generator with a fixed start.
# v6.14x (ARM) = v6.13c + the form of Claude for the change sent
# for v6.14:
#   37x: a root whose expected frame held a due sighting, and whose
#        expected frame came exactly, records that sighting also
#        when another root rebuilds the frame. On a miss nothing is
#        done beyond the DEDUCED line of v6.13.
# v6.13c = v6.13 + one change as sent. Speed only.
#   change 36: the engine keeps a set of frame starts for each
#              signature. count_occurrences() reads the size of that
#              set. It does not walk every channel.
# v6.13 = v6.12x + one change, Claude's translation of Turtle (12-09):
# "deduce is just the frame decomposition rebuild but timestep +1
# instead of now." and "you basically just do an overlay and do a
# bit comparison there."
#   change 35: deduce() writes the frame each root node expects next.
#              overlay() lays the frame that comes over the expected
#              frame and compares the bits. One DEDUCED line per root
#              per frame. Nothing else is changed.
#   (The build-1 note further down names deduce as not built. From
#   this version it is built, in the form above.)
# v6.12x (ARM) = v6.11x + the form of Claude for the change sent for v6.12:
#   34x: a provisional root takes a break only when its residual has
#        structure. When it has none, the root stays provisional and
#        focus() runs on the frame.
# v6.11x (ARM) = v6.10g + change 32 as sent + two changes of Claude's
# in place of the sent 31 and 33:
#   31x: a period that stops ("cycles"); a part with one stride is
#        written as one point, every k bits, n times, when that is
#        shorter and the same bits. The stride is recorded always.
#   33x: a frame is evidence for a node when it lies inside the
#        node's extent.
# v6.10g = v6.10f + a device choice for one job (the lags of every
# layer of a window): plain, array on the processor, or array on the
# GPU, taken from a measured time table kept per hardware signature.
# Speed only. Every version gives the same answer.
# v6.10f = v6.10 with two subroutines rewritten for speed only:
# smallest_exact_lag() and the layer step of difference_at_a_lag().
# No rule, order or constant is changed. The record is checked equal
# to v6.10 on every specimen and picture.
# v6.10 = v6.9 + Claude's translation of Turtle (12-09): "the system
# should have been able to find this fault for itself too" and "that
# can only be found by identifying the local patterns, then comparing
# the local patterns to each other. you build a tree structure, then
# compare these trees to other trees to see if they make a subset
# within a larger tree."
#   change 28: the secondary loop, compare_held_patterns(): mint a
#              part when one shape is held at FLOOR places; put each
#              part to each held pattern at every lag; record what
#              holds what; rewrite when shorter.
#   change 29: the same comparison for two period nodes (one motif
#              is the other, turned).
#   change 30: the offset of a reference is a move along the stream.
#   Not built: order inside one pattern.
# v6.9 = v6.8 + five pieces as sent:
#   change 23: RefOp takes an offset (as sent: the bits are turned
#              inside the span). find_moved_part() is Claude's code
#              for the finder, which was sent as prose.
#   change 24: new_hypothesis(): the same written form as a standing
#              node is that node. (One repair: the order of two calls.)
#   change 25: focus(): the wide window reaches back from the current
#              frame by 2, 4, 8 frames.
#   change 26: a node made by focus() from fewer than FLOOR frames is
#              provisional. The main loop for it is Claude's fill.
#   change 27: PeriodOp takes a motif that is a structure. (One
#              repair: a stored length.) Nothing makes such a motif.
# v6.8 = v6.7 + three pieces as sent:
#   change 20: evaluate_channels(): at FLOOR sightings the try to make
#              a node runs at any spacing. Spacing only sets the kind.
#   change 21: when no root rebuilds a frame, the break goes to every
#              root. handle_break() takes precomputed_residual.
#   change 22: focus() with the doubling schedule (2, 4, 8 frames).
#   Claude's: one repair in focus() (MAX_WIDEN_FRAMES moved up); the
#   PROMOTED_TO_CHANNEL record and the count upkeep are kept;
#   navigate() is kept before handle_break(); specimens sphinx_uneven,
#   lion_human_horse, late_long_period.
#   get_best_description_length() is still in the file. Nothing calls it.
# v6.7 = v6.6 + Turtle's clarification: "it can take a part of
# something else. like sphinx is lion body with head (human)".
# Claude's translation, five changes:
#   change 15: one written form per stored structure (canonical()).
#   change 16: operator "ref": a part may be a reference to another
#              node or to a part of another node.
#   change 17: a part that a standing node already holds is stored as
#              a reference to it (link_parts()).
#   change 18: more than one root: a root is not broken by a frame
#              that another root rebuilds.
#   change 19: a DETERMINISTIC observed unknown may graduate into a
#              node of its own.
#   Specimen sphinx is Claude's, from Turtle's example.
# v6.6 = v6.5 + the observed-unknown correction Turtle sent:
#   change 12: ChannelKind ONE_OFF -> OBSERVED_UNKNOWN; Channel gains
#              observed_count.
#   change 13: handle_break() as sent: structure in the residual is
#              an OBSERVED UNKNOWN with count 1. No conclusion drawn.
#   change 14: evaluate_channels() as sent, after every frame:
#              promoted when seen FLOOR (5) times.
#   Claude's fills: mechanism_signature, count_occurrences, the kind
#   at promotion (evenly spaced -> DETERMINISTIC), the export of
#   observed unknowns, specimens irregular_flips and regular_flips.
# v6.5 = v6.4 + Turtle's correction "functional granularity and the
# multi-resolution tree", as four changes:
#   change 8:  same spans + shorter description = decomposition with
#              containment. The shorter structure is a CHILD of the
#              longer. The parent is not retired. Both stay active.
#   change 9:  lineage entries carry their kind (CONTAINS or
#              SUPERSEDED_BY); compile_knowledge_tree() walks the
#              lineage and nests contained nodes.
#   change 10: gap-driven navigation in the main loop (section 12).
#   change 11: functional_level(), a query.
#   Specimen two_descriptions_flip is Claude's.
# v6.4 = v6.3 + one change of Claude's, from the spec ("the engine
# reprocesses outputs"):
#   change 7: reprocess_outputs() -- see section 10 below.
# v6.3 = v6.2 + two changes Turtle sent, listed:
#   change 5: comparison_test() as sent: same spans and a shorter
#             description supersedes. The elided branches are the
#             existing ones, kept.
#   change 6: focus() and get_best_description_length() as sent:
#             widening capped at 2 x the best known description.
#             The fixed cap of 4 frames is gone. Existing tail kept.
#   Specimen two_descriptions is Claude's.
# v6.2 = v6.1 + one change of Claude's, from the spec's difference loop:
#   change 4: detection gains the step "difference at a lag" (see
#             difference_at_a_lag). Two periodic sources only.
# v6.1 = build 1 + three changes Turtle sent, listed:
#   change 1: specimen true_xor_composed (61-bit XOR 67-bit) added.
#   change 2: interrogate() as sent: a resolved placeholder leaves
#             the bench. (Repair: its format string read "% %d".)
#   change 3: focus() as sent: widening capped at
#             MAX_WIDEN_MULTIPLE = 4 frames.
# The notes below are build 1's.
# Information detection by ablative rebuilding.
# Substrate: append-only bitstream. No semantic primitives.
# Acceptance: native-grain bit-exact regeneration + compression.
#
# Built from the v6.0 pseudocode Turtle passed in. Section numbers
# follow that pseudocode. v4.x is a different file and is untouched.
#
# AS WRITTEN IN THE PSEUDOCODE: enums, content addressing, data
# structures, bit log, store, records, generate dispatch, the three
# acceptance tests, residual, break routing, comparison test, status
# life cycle read by matching, export of tree and waiting register,
# main loop order, calibration specimens.
#
# CLAUDE'S FILLS FOR THE [CORE] STUBS (each one is a decision of mine):
#   - one log element = one bit; bytes enter most significant bit first
#   - perceive: fixed frames of FRAME bits (chunking is NOT searched)
#   - description length: one serialized character against one bit,
#     as the pseudocode compares them
#   - operator 'point' (ones at listed positions) for one-off events
#   - detect_structure: const -> smallest exact lag -> few points ->
#     one level of "best lag, then structure in the residual"
#   - focus: native-grain lag sweep; on failure the span widens back
#     to the first unresolved placeholder ("hunt: widen")
#   - context_matches: every standing hypothesis tries every frame
#   - interrogate: bind and sharpen only
#
# NOT BUILT IN THIS VERSION: coarse (downsampled) views, deterministic
# and stochastic channels, the difference-depth loop past one residual
# level, forward chaining (deduce), the rebuild branch of placeholder
# interrogation, superposition decomposition in the comparison test.
# ============================================================
from dataclasses import dataclass, field
from hashlib import sha256
from collections import defaultdict     # [REPAIR, Claude's] the sent piece uses defaultdict and does not import it
import json, random, sys, time

FRAME = 1024               # bits per frame (Claude's starting choice)
RESIDUAL_DEPTH = 1         # levels of "structure in the residual"
FLOOR = 5                  # an observed unknown seen this many times is promoted


# ------------------------------------------------------------
# 0. ENUMS
# ------------------------------------------------------------
class Status:
    ACTIVE = 'ACTIVE'
    BOUNDED = 'BOUNDED'
    IN_COMPARISON = 'IN_COMPARISON'
    RETIRED = 'RETIRED'
    PART = 'PART'              # v6.10: a part. It has no place of its own and is not put to frames.


class ChannelKind:
    DETERMINISTIC = 'DETERMINISTIC'
    STOCHASTIC = 'STOCHASTIC'
    OBSERVED_UNKNOWN = 'OBSERVED_UNKNOWN'  # Replaces ONE_OFF


# ------------------------------------------------------------
# 1. CONTENT ADDRESSING (stable; no builtin hash)
# ------------------------------------------------------------
def content_address(bits) -> str:
    canonical = json.dumps({'bits': list(bits)}, sort_keys=True)
    return sha256(canonical.encode()).hexdigest()


# ------------------------------------------------------------
# 2. DATA STRUCTURES
# ------------------------------------------------------------
@dataclass(frozen=True)
class Span:
    start: int
    length: int


@dataclass
class Frame:
    span: Span
    signature: str
    role: str


@dataclass
class Structure:
    op: str
    params: dict = field(default_factory=dict)
    children: list = field(default_factory=list)


@dataclass
class Ledger:
    confirmations: int = 0
    breaks: list = field(default_factory=list)
    last_verified: int = 0


@dataclass
class Hypothesis:
    id: str
    structure: Structure
    context_sig: str
    evidence: list = field(default_factory=list)     # Span references
    ledger: Ledger = field(default_factory=Ledger)
    status: str = Status.ACTIVE
    parent_id: str = None
    channels: list = field(default_factory=list)
    boundaries: list = field(default_factory=list)


@dataclass
class Channel:
    id: str
    kind: str
    mechanism: Structure
    observed_count: int = 1                # Starts at 1
    span: Span = None
    support: set = None
    bound: int = None
    signature: str = None                  # the deviation with its position taken out


@dataclass
class Constraint:
    requirement: object
    provenance: str


@dataclass
class Placeholder:
    id: str
    required_by: str
    constraints: list = field(default_factory=list)
    bracket: object = None            # the open bracket IS the shape
    status: str = 'UNRESOLVED'
    resolved_as: str = None


@dataclass
class Record:
    kind: str
    target: object
    index: int


# ------------------------------------------------------------
# 3. BIT LOG & STORE
# ------------------------------------------------------------
class BitLog:
    """Append-only. The evidence base. Everything else is a view."""
    def __init__(self):
        self.bits = bytearray()          # one element = one bit (0 or 1)

    def append(self, bits):
        self.bits.extend(bits)

    def read(self, span: Span):
        return bytes(self.bits[span.start: span.start + span.length])


class Store:
    def __init__(self):
        self.records = {}
        self.hypotheses = {}
        self.channels = {}
        self.placeholders = {}
        self.waiting = []
        self.bench = []
        self.lineage = []
        self.signature_starts = defaultdict(set)   # v6.13c change 36: signature -> frame starts of its sightings
        # v6.15x change 39x: tables for direct lookups
        self.signature_group = defaultdict(list)   # signature -> its channels, in the order made
        self.signature_gaps = defaultdict(set)     # signature -> the steps between its places (a place can repeat)
        self.signature_last = {}                   # signature -> its last place
        self.signature_promoted = set()            # signatures that have reached the floor
        self.channel_root = {}                     # channel id -> the node it is on
        self.root_groups = {}                      # (node id, signature) -> the record deduce() reads
        self.root_due = defaultdict(list)          # node id -> its signatures with a DETERMINISTIC channel
        self.contained = set()                     # the nodes under another node
        self.children = defaultdict(list)          # node id -> the nodes under it, in lineage order
        self.new_channels = []                     # the channels made in this frame
        self.open_unknowns = 0                     # v6.16x change 43x: how many unknowns are open


def log_record(store, name, kind, target, index):
    store.records.setdefault(name, []).append(Record(kind, target, index))


# ------------------------------------------------------------
# 4. STRUCTURES & OPERATOR BASIS (extensible)
# ------------------------------------------------------------
def serialize(s: Structure):
    # v6.9 change 27 (Claude): a motif may be a structure, so params are walked too
    params = {k: (serialize(v) if isinstance(v, Structure) else v) for k, v in s.params.items()}
    return {'op': s.op, 'params': params, 'children': [serialize(c) for c in s.children]}


def generate(structure: Structure, span: Span, log: BitLog):
    return BASIS[structure.op].generate(structure, span, log)


def description_length(structure: Structure) -> int:
    return len(json.dumps(serialize(structure), sort_keys=True))


class ConstOp:
    def generate(self, s, span, log):
        return bytes([s.params['bit']]) * span.length


class PeriodOp:
    def generate(self, s, span, log):
        motif = s.params['motif']
        phase = s.params.get('phase', 0)

        # If motif is a structure (e.g., xor, const), generate it first
        if isinstance(motif, Structure):
            # Generate one full cycle of the motif structure
            # [REPAIR, Claude's] as sent: motif_len = description_length(motif).
            # That is a count of characters, not the length of the motif in
            # bits. The stored length is used (the sent comment names it).
            motif_len = s.params['length']
            cycle_bits = generate(motif, Span(0, motif_len), log)
        else:
            # Legacy: motif is a string of '0's and '1's
            cycle_bits = [int(b) for b in motif]
            motif_len = len(cycle_bits)

        m = len(cycle_bits)
        cycles = s.params.get('cycles')
        if cycles is not None:
            # v6.11x [Claude's]: a period that starts and stops. The motif is
            # written `cycles` times, from position -phase. Nothing elsewhere.
            out = bytearray(span.length)
            for i in range(span.length):
                k = span.start + i + phase
                if 0 <= k < m * cycles and cycle_bits[k % m] == 1:
                    out[i] = 1
            return bytes(out)
        return bytes(1 if cycle_bits[(span.start + i + phase) % m] == 1 else 0
                     for i in range(span.length))


class XorOp:
    def generate(self, s, span, log):
        parts = [generate(c, span, log) for c in s.children]
        return bytes(x ^ y for x, y in zip(parts[0], parts[1]))


class PointOp:
    """Ones at listed absolute positions; zero elsewhere. (Claude's
    operator, for a one-off event.)"""
    def generate(self, s, span, log):
        out = bytearray(span.length)
        for p in s.params['at']:
            if span.start <= p < span.start + span.length:
                out[p - span.start] = 1
        return bytes(out)


class RefOp:
    """v6.9: A reference to another node's part, with an optional spatial offset."""
    def generate(self, s, span, log):
        node = log.nodes[s.params['node']]
        k = s.params.get('part')
        target = node.structure if k is None else node.structure.children[k]

        # v6.10 change 30 [Claude]: the offset is a move along the stream.
        # The part is generated where it stands when it is moved `offset`
        # bits later. (As sent in v6.9 the bits were turned inside one
        # span. That cannot carry a part into another frame.)
        offset = s.params.get('offset', 0)
        out = bytearray(generate(target, Span(span.start - offset, span.length), log))

        if s.params.get('invert'):
            out = bytearray(1 - b for b in out)

        return bytes(out)


BASIS = {'const': ConstOp(), 'period': PeriodOp(), 'xor': XorOp(), 'point': PointOp(), 'ref': RefOp()}


# ------------------------------------------------------------
# v6.7 changes 15 and 17: ONE WRITTEN FORM, AND PARTS BY REFERENCE
# ------------------------------------------------------------
def complement_motif(m):
    return ''.join('1' if c == '0' else '0' for c in m)


def canonical(s):
    """change 15: one written form per structure, so the same part has
    the same content address wherever it is found. A period is written
    from absolute position 0. The two sources of an xor are ordered by
    length, and the pair is written with the polarity in which the first
    source starts with 0 (inverting both leaves the xor unchanged)."""
    if s.op == 'period':
        if s.params.get('cycles') is not None:            # v6.11x: a period that stops keeps its writing
            return s
        m = s.params['motif']
        if isinstance(m, Structure):                      # v6.9 change 27
            return Structure('period', {'motif': canonical(m), 'phase': s.params.get('phase', 0),
                                        'length': s.params['length']})
        ph = s.params.get('phase', 0) % len(m)
        if ph:
            m = ''.join(m[(k + ph) % len(m)] for k in range(len(m)))
        return Structure('period', {'motif': m, 'phase': 0})
    if s.op == 'xor':
        kids = [canonical(c) for c in s.children]
        if len(kids) == 2 and all(k.op == 'period' and isinstance(k.params['motif'], str) for k in kids):
            kids.sort(key=lambda k: len(k.params['motif']))
            if kids[0].params['motif'][0] == '1':
                kids = [Structure('period', {'motif': complement_motif(k.params['motif']), 'phase': 0}) for k in kids]
        return Structure('xor', dict(s.params), kids)
    return s


def structure_address(s) -> str:
    return sha256(json.dumps(serialize(s), sort_keys=True).encode()).hexdigest()


def part_index(engine):
    """Content address -> (node, part number, inverted) for every period
    part that a standing node holds."""
    idx = {}
    for h in engine.store.hypotheses.values():
        if h.status == Status.RETIRED:
            continue
        st = h.structure
        parts = [(None, st)] if st.op == 'period' else [(k, c) for k, c in enumerate(st.children)]
        for k, c in parts:
            if c.op != 'period' or not isinstance(c.params['motif'], str) or c.params.get('cycles') is not None:
                continue
            idx.setdefault(structure_address(c), (h.id, k, 0))
            inv = Structure('period', {'motif': complement_motif(c.params['motif']), 'phase': c.params['phase']})
            idx.setdefault(structure_address(inv), (h.id, k, 1))
    return idx


def link_parts(engine, s):
    """change 17: a part that is already a part of a standing node is
    stored as a reference to it, when the reference is the shorter
    writing."""
    if s.op != 'xor':
        return s
    idx = part_index(engine)
    kids = []
    for c in s.children:
        hit = idx.get(structure_address(c)) if c.op == 'period' else None
        if hit:
            r = Structure('ref', {'node': hit[0], 'part': hit[1], 'invert': hit[2]})
            c = r if description_length(r) < description_length(c) else c
        kids.append(c)
    return Structure('xor', dict(s.params), kids)


# ------------------------------------------------------------
# 5. ACCEPTANCE TESTS (native grain, exact, compressive)
# ------------------------------------------------------------
def regenerates_exactly(structure, spans, log) -> bool:
    return all(generate(structure, sp, log) == log.read(sp) for sp in spans)


def compresses(structure, spans) -> bool:
    return description_length(structure) < sum(sp.length for sp in spans)


def accept_native(structure, spans, log) -> bool:
    return regenerates_exactly(structure, spans, log) and compresses(structure, spans)


def residual(structure, span, log):
    pred = generate(structure, span, log)
    actual = log.read(span)
    return bytes(p ^ a for p, a in zip(pred, actual))


# ------------------------------------------------------------
# [CORE fill] DETECTION on a run of bits that starts at `start`
# ------------------------------------------------------------
def lag_energy(bits):
    """Residual energy of the lag XOR at every lag 1..n/2 (the
    alignment primitive on bits): how many positions differ."""
    n = len(bits)
    x = int(''.join('1' if b else '0' for b in bits), 2) if n else 0
    out = {}
    for L in range(1, n // 2 + 1):
        d = (x ^ (x >> L)) & ((1 << (n - L)) - 1)
        out[L] = d.bit_count() if hasattr(d, 'bit_count') else bin(d).count('1')   # [v6.10f, speed only] the same count
    return out


def smallest_exact_lag(bits):
    """The smallest L in 1..n/2 with bits[L:] == bits[:n-L], or None.
    [v6.10f, speed only, Claude's] An exact lag L puts the first 32
    elements again at position L, and it puts the last 32 elements again
    so that they end at position n - L. So a lag is tested only when both
    of these hold for it. The lags are taken in rising order. The full
    test on each is the same as before. The answer is the same."""
    n = len(bits)
    K = 32
    if n < 4 * K or not isinstance(bits, (bytes, bytearray)):
        for L in range(1, n // 2 + 1):
            if bits[L:] == bits[:n - L]:
                return L
        return None
    head, tail = bits[:K], bits[n - K:]
    half = n // 2
    p = bits.rfind(tail, 0, n - 1)           # the last 32 again, ending at n - Lt
    if p == -1:
        return None
    Lt = n - K - p
    L = bits.find(head, 1)                   # the first 32 again, at L
    while L != -1 and L <= half and Lt <= half:
        if L < Lt:
            L = bits.find(head, Lt)
        elif Lt < L:
            p = bits.rfind(tail, 0, n - L)
            if p == -1:
                return None
            Lt = n - K - p
        else:
            if bits[L:] == bits[:n - L]:
                return L
            L = bits.find(head, L + 1)
    return None


def period_structure(bits, start, L):
    motif = ''.join('1' if b else '0' for b in bits[:L])
    return Structure('period', {'motif': motif, 'phase': (-start) % L})


# ------------------------------------------------------------
# [CORE fill] v6.2 change 4: DIFFERENCE AT A LAG
# The spec's difference loop, with the lag XOR as the operator, for
# two periodic sources. Take the lag XOR of the signal at lag L.
#   layer is zero            -> too deep: a plain period (found earlier)
#   layer has an exact period q -> simple and not zero: the right layer.
#       The signal is read as a source of period L XOR a source of
#       period q. Their motifs are solved from the bits.
#   otherwise                -> not this lag.
# The result still has to pass the normal acceptance test.
# ------------------------------------------------------------
def solve_two_periods(bits, p, q):
    """Find motif a (p bits) and motif b (q bits) with
    a[j % p] XOR b[j % q] == bits[j] for every j. Each bit gives one
    equation between two unknowns. Returns (a, b), or None if the bits
    contradict the reading."""
    N = p + q
    parent = list(range(N))
    par = [0] * N                       # parity of a node against its root

    def find(v):
        path = []
        while parent[v] != v:
            path.append(v)
            v = parent[v]
        acc = 0
        for u in reversed(path):
            acc ^= par[u]
            par[u] = acc
            parent[u] = v
        return v

    for j, x in enumerate(bits):
        u, w = j % p, p + (j % q)
        ru, rw = find(u), find(w)
        pu = par[u] if u != ru else 0
        pw = par[w] if w != rw else 0
        if ru == rw:
            if (pu ^ pw) != x:
                return None
        else:
            parent[ru] = rw
            par[ru] = pu ^ pw ^ x
    val = []
    for v in range(N):
        r = find(v)
        val.append(par[v] if v != r else 0)
    return val[:p], val[p:]


# ------------------------------------------------------------
# [v6.10g, speed only, Claude's build] THE DEVICE CHOICE
# Turtle, 12-09: "we could set it to have gpu time tables and just
# choose gpu or cpu depending on which job is faster." and "it can even
# lock the hardware specks and have a lookup. if it detects something
# has changed or is on a different machine with different hardware
# reference or retest."
#
# One job has more than one version here: the lags of every layer of
# one window (the inner step of difference_at_a_lag). Every version
# gives the same answer.
#   "cpu"        the plain subroutine
#   "cpu_array"  the same job as array arithmetic (numpy)
#   "gpu"        the same array code through cupy
# time_table.json, beside this file, holds one time table for each
# hardware signature. time_table.py measures and writes it. This file
# only reads it. With no table for this hardware the plain version is
# used. DE_DEVICE=cpu|cpu_array|gpu forces one version (for checks).
# ------------------------------------------------------------
import os as _os
TIME_TABLE_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'time_table.json')
_TABLE = None
_GPU = None                        # the cupy module after first use; False when there is none
DEVICE_USE = {}                    # version -> number of jobs done with it (a count)


def _gpu():
    global _GPU
    if _GPU is None:
        try:
            import cupy
            int(cupy.zeros(2, dtype=cupy.uint8).sum())      # is a device there
            _GPU = cupy
        except Exception:
            _GPU = False
    return _GPU


def hardware_signature():
    """The hardware and the libraries this copy runs on. One time table is kept per signature."""
    import platform
    sig = {'system': platform.system(), 'machine': platform.machine(), 'cpu': '',
           'logical_processors': _os.cpu_count(), 'python': platform.python_version()}
    try:
        with open('/proc/cpuinfo') as f:
            for line in f:
                if line.startswith('model name'):
                    sig['cpu'] = line.split(':', 1)[1].strip()
                    break
    except Exception:
        pass
    if not sig['cpu']:
        sig['cpu'] = _os.environ.get('PROCESSOR_IDENTIFIER', '') or platform.processor()
    try:
        sig['memory_gb'] = round(_os.sysconf('SC_PAGE_SIZE') * _os.sysconf('SC_PHYS_PAGES') / 2 ** 30)
    except Exception:
        try:
            import ctypes

            class _MS(ctypes.Structure):
                _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong)] + \
                           [(k, ctypes.c_ulonglong) for k in ('ullTotalPhys', 'ullAvailPhys', 'ullTotalPageFile',
                                                              'ullAvailPageFile', 'ullTotalVirtual', 'ullAvailVirtual',
                                                              'sullAvailExtendedVirtual')]
            ms = _MS()
            ms.dwLength = ctypes.sizeof(_MS)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms))
            sig['memory_gb'] = round(ms.ullTotalPhys / 2 ** 30)
        except Exception:
            sig['memory_gb'] = None
    try:
        import numpy
        sig['numpy'] = numpy.__version__
    except Exception:
        sig['numpy'] = None
    g = _gpu()
    if g:
        try:
            name = g.cuda.runtime.getDeviceProperties(0)['name']
            name = name.decode() if isinstance(name, bytes) else str(name)
        except Exception:
            name = 'device 0'
        try:
            mem = round(g.cuda.Device(0).mem_info[1] / 2 ** 30)
        except Exception:
            mem = None
        sig['gpu'] = {'name': name, 'memory_gb': mem, 'cupy': g.__version__}
    else:
        sig['gpu'] = None
    return sig


def table_key(sig=None):
    return sha256(json.dumps(sig if sig is not None else hardware_signature(), sort_keys=True).encode()).hexdigest()[:16]


def _load_table():
    global _TABLE
    if _TABLE is None:
        _TABLE = {}
        try:
            with open(TIME_TABLE_FILE) as f:
                # the runner hands the key down, so a worker does not have to wake the GPU to read its name
                _TABLE = json.load(f).get('tables', {}).get(_os.environ.get('DE_TABLE_KEY') or table_key(), {})
        except Exception:
            pass
    return _TABLE


def choose_device(n):
    """The faster version for a window of n elements, by the time table of this hardware."""
    forced = _os.environ.get('DE_DEVICE')
    if forced:
        return forced
    rows = _load_table().get('all_layer_lags', [])
    if not rows:
        return 'cpu'
    at_least = [r for r in rows if r['bits'] >= n]
    row = min(at_least, key=lambda r: r['bits']) if at_least else max(rows, key=lambda r: r['bits'])
    times = {dev: sec for dev, sec in row['seconds'].items() if sec is not None}
    return min(times, key=times.get) if times else 'cpu'


def all_layer_lags_plain(bits):
    """Q[L] = the smallest exact lag of the layer at lag L, or None. None also for a zero layer."""
    n = len(bits)
    Q = [None] * (n // 2 + 1)
    for L in range(1, n // 2 + 1):
        # the layer, made by one XOR of the two runs taken as whole numbers (one element = one byte)
        d = int.from_bytes(bits[L:], 'big') ^ int.from_bytes(bits[:n - L], 'big')
        if d == 0:
            continue                    # zero: too deep
        Q[L] = smallest_exact_lag(d.to_bytes(n - L, 'big'))
    return Q


def all_layer_lags_array(bits, xp, elements_per_block):
    """The same answer as all_layer_lags_plain(), by array arithmetic.
    xp is numpy or cupy. For every layer at once: a weighted running sum
    marks each lag q for which layer[q:] and layer[:m-q] have the same
    sum. An exact lag always has the same sum, so no exact lag is missed.
    The smallest marked lag then gets the unchanged full test. If it
    fails that test, the plain subroutine gives the answer for that layer."""
    import numpy as _np
    n = len(bits)
    half = n // 2
    Q = [None] * (half + 1)
    if half < 1:
        return Q
    to_host = xp.asnumpy if hasattr(xp, 'asnumpy') else (lambda a: a)
    b = xp.asarray(_np.frombuffer(bytes(bits), dtype=_np.uint8))
    weights = _np.ones(n + 1, dtype=_np.uint64)
    weights[1:] = 0x9E3779B97F4A7C15
    w = xp.asarray(_np.cumprod(weights, dtype=_np.uint64))          # w[t] = r^t, in 64 bits
    t = xp.arange(n)
    qs = xp.arange(1, half + 1)
    block = max(1, elements_per_block // n)
    for L0 in range(1, half + 1, block):
        Ls = xp.arange(L0, min(L0 + block, half + 1))
        m = n - Ls
        idx = t[None, :] + Ls[:, None]
        A = xp.where(idx < n, b[xp.minimum(idx, n - 1)] ^ b[None, :], 0).astype(xp.uint64)   # A[i, t] = layer at lag Ls[i]
        P = xp.zeros((int(Ls.shape[0]), n + 1), dtype=xp.uint64)
        P[:, 1:] = xp.cumsum(A * w[None, :n], axis=1, dtype=xp.uint64)
        total = P[:, n]
        gi = xp.maximum(m[:, None] - qs[None, :], 0)
        ok = (total[:, None] - P[:, 1:half + 1]) == (w[1:half + 1][None, :] * xp.take_along_axis(P, gi, axis=1))
        ok &= qs[None, :] <= (m[:, None] // 2)
        ok &= A.any(axis=1)[:, None]                                 # a zero layer has no lag here
        has, first = to_host(ok.any(axis=1)), to_host(ok.argmax(axis=1))
        for i in range(len(has)):
            if not has[i]:
                continue
            L, q = L0 + i, int(first[i]) + 1
            d = int.from_bytes(bits[L:], 'big') ^ int.from_bytes(bits[:n - L], 'big')
            layer = d.to_bytes(n - L, 'big')
            Q[L] = q if layer[q:] == layer[:n - L - q] else smallest_exact_lag(layer)
    return Q


def all_layer_lags(bits):
    dev = choose_device(len(bits))
    if dev == 'gpu' and not _gpu():
        dev = 'cpu'
    if dev == 'cpu_array':
        try:
            import numpy
        except Exception:
            dev = 'cpu'
    DEVICE_USE[dev] = DEVICE_USE.get(dev, 0) + 1
    if dev == 'cpu_array':
        return all_layer_lags_array(bits, numpy, 2_000_000)
    if dev == 'gpu':
        return all_layer_lags_array(bits, _gpu(), 200_000_000)
    return all_layer_lags_plain(bits)


def difference_at_a_lag(bits, start):
    bits = bytes(bits)
    n = len(bits)
    Q = all_layer_lags(bits)            # [v6.10g] one job, more than one version, the same answer
    best = None
    for L in range(1, n // 2 + 1):
        q = Q[L]
        if q is None or q == L:
            continue
        if best is None or L + q < best[0] + best[1]:
            best = (L, q)
    if best is None:
        return None
    p, q = best
    sol = solve_two_periods(bits, p, q)
    if sol is None:
        return None
    a, b = sol
    A = Structure('period', {'motif': ''.join(map(str, a)), 'phase': (-start) % p})
    B = Structure('period', {'motif': ''.join(map(str, b)), 'phase': (-start) % q})
    return Structure('xor', {}, [A, B])


def detect_structure(bits, start, depth=0):
    """Returns a Structure that regenerates `bits` exactly and is
    smaller than them, or None."""
    n = len(bits)
    span = Span(start, n)
    if n == 0:
        return None
    # const
    if bits.count(bits[0]) == n:
        s = Structure('const', {'bit': bits[0]})
        return s if compresses(s, [span]) else None
    # period: the smallest lag whose lag XOR is zero
    L = smallest_exact_lag(bits)
    if L is not None:
        s = period_structure(bits, start, L)
        if compresses(s, [span]):
            return s
    # a few points
    ones = [start + i for i, b in enumerate(bits) if b]
    s = Structure('point', {'at': ones})
    if compresses(s, [span]):
        return s
    # v6.2 change 4: difference at a lag (two periodic sources)
    s = difference_at_a_lag(bits, start)
    if s is not None and compresses(s, [span]):
        return s
    # one level down: best lag, then structure in the residual
    if depth < RESIDUAL_DEPTH and n >= 4:
        en = lag_energy(bits)
        best = min(en, key=lambda k: (en[k], k))
        T = period_structure(bits, start, best)
        pred = BASIS['period'].generate(T, span, None)
        R = bytes(p ^ a for p, a in zip(pred, bits))
        X = detect_structure(R, start, depth + 1)
        if X is not None:
            s = Structure('xor', {}, [T, X])
            if compresses(s, [span]):
                return s
    return None


# ------------------------------------------------------------
# 6. FOCUS (native-grain sweep; widen when a frame shows nothing)
# ------------------------------------------------------------
def mint_placeholder(engine, bracket, required_by):
    pid = '?%s_%d' % (required_by, len(engine.store.placeholders))
    sp = bracket['span']
    ph = Placeholder(
        id=pid, required_by=required_by,
        constraints=[Constraint('regenerates bits %d..%d exactly' % (sp[0], sp[0] + sp[1] - 1), 'acceptance'),
                     Constraint('is described in fewer than %d characters' % sp[1], 'acceptance')],
        bracket=bracket)
    engine.store.placeholders[pid] = ph
    engine.store.bench.append(('unresolved bracket', sp))
    log_record(engine.store, pid, 'PLACEHOLDER', bracket, sp[0])
    return ph


def get_best_description_length(engine, span):
    """Find the shortest description length of any active hypothesis covering this span."""
    best_len = span.length  # Worst case: no compression
    for h in engine.store.hypotheses.values():
        if h.status in (Status.ACTIVE, Status.BOUNDED):
            # Check if this hypothesis covers any part of the current span
            for ev_span in h.evidence:
                if ev_span.start <= span.start + span.length and ev_span.start + ev_span.length >= span.start:
                    best_len = min(best_len, description_length(h.structure))
    return best_len

def focus(engine, span: Span):
    bits = engine.log.read(span)
    T = detect_structure(bits, span.start)
    if T is not None and accept_native(T, [span], engine.log):
        return T, span

    MAX_WIDEN_FRAMES = 8
    # v6.16x change 43x: the list of open unknowns was only read as "is
    # there one?". A count answers that. No list is built.
    if engine.store.open_unknowns:
        # v6.9: Anchor the window to the CURRENT span, reaching backward
        for frames in [2, 4, 8]:
            if frames > MAX_WIDEN_FRAMES:
                break

            # Reach backward from the current span's start
            backward_bits = frames * FRAME
            wide_start = max(0, span.start - backward_bits)
            wide_length = (span.start + span.length) - wide_start

            wide = Span(wide_start, wide_length)
            Tw = detect_structure(engine.log.read(wide), wide.start)

            if Tw is not None and accept_native(Tw, [wide], engine.log):
                return Tw, wide

    # If all widening attempts fail, mint placeholder
    en = lag_energy(bits)
    best = min(en, key=lambda k: (en[k], k))
    bracket = {
        'span': (span.start, span.length),
        'ruled_out': ['const', 'exact period up to %d' % (span.length // 2), 'a short list of points', 'best lag plus structured residual', 'backward widening up to %d frames' % MAX_WIDEN_FRAMES],
        'best_lag': best,
        'residual_energy_at_best_lag': en[best],
        'ones': sum(bits)
    }
    return mint_placeholder(engine, bracket, required_by='focus'), span


# ------------------------------------------------------------
# 7. BREAK HANDLING (signal, not execution)
# ------------------------------------------------------------
def mechanism_signature(X):
    """[Claude's fill] The deviation with its position taken out. Two
    breaks show "the same thing" when this is equal. For points: the
    offsets between the points."""
    d = serialize(X)
    if X.op == 'point':
        at = X.params['at']
        d = {'op': 'point', 'offsets': [p - at[0] for p in at]}
    if X.op == 'ref':                                  # v6.9: the offset is the position
        d = {'op': 'ref', 'node': X.params['node'], 'part': X.params.get('part')}
    return sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()


def accept_channel(ch, R, engine) -> bool:
    if ch.kind == ChannelKind.OBSERVED_UNKNOWN:
        return compresses(ch.mechanism, [ch.span])
    return False                      # other kinds: not built in this version


# ------------------------------------------------------------
# v6.15x change 39x: DIRECT LOOKUPS. Claude's form of Turtle's
# proposal (12-10): "O(1) lookups for direct calls and random
# selection of other things for reprocessing. so instead of all
# permutations, we do ab, bc, cd, de".
# The tables are brought up to date where a thing is made or changed.
# No rule is changed by them.
# ------------------------------------------------------------
SERIAL_WINDOW = 10         # as sent: how many of the newest things are always tried
SAMPLE = 15                # as sent: how many other things are taken at random


def number_of(oid):
    return int(oid.split('_')[1])


def rank_of(oid):
    """The order of the full walk: nodes and parts first, then channels."""
    return (0, number_of(oid)) if oid.startswith('HYP_') else (1, number_of(oid))


def pending_came(engine, g, ch):
    """v6.18x change 47x: a sighting of this signature came on this node
    while a run of unobserved steps was open. The pending sighting has come.
    [Claude's] "Came" is read from the break step: the new channel has the
    signature of the sighting that was due. The frame is not searched."""
    if g['unobserved_start'] is None:
        return
    start = ch.span.start
    if g['unobserved_end'] == start:
        # The overlay counted this frame as an unobserved step. The sighting did
        # come in this frame, at another place. The step is taken out of the
        # run, and the move is written.
        g['unobserved_steps'] -= 1
        last = g['channel']
        e_last, e_new = extent(last.mechanism, engine.log), extent(ch.mechanism, engine.log)
        if e_last is not None and e_new is not None:
            expected_at = e_last[0] + (start - g['last'])
            log_record(engine.store, ch.id, 'CAME_MOVED',
                       {'due': last.id, 'expected_at': expected_at, 'came_at': e_new[0],
                        'moved_by': e_new[0] - expected_at}, start)
        if g['unobserved_steps'] > 0:
            g['unobserved_end'] = start - (g['second'] - g['first'])
    if g['unobserved_steps'] > 0:
        close_unobserved_span(engine, g)                   # the steps where it did not come
    else:
        g['unobserved_start'] = None
        g['unobserved_end'] = None


def note_channel(engine, hyp, ch):
    """A channel was made. The tables of its signature and of its node are brought up to date."""
    st = engine.store
    sig, start = ch.signature, ch.span.start
    if st.signature_group[sig]:
        st.signature_gaps[sig].add(start - st.signature_last[sig])
    st.signature_group[sig].append(ch)
    st.signature_last[sig] = start
    st.channel_root[ch.id] = hyp.id
    st.new_channels.append(ch)
    g = st.root_groups.get((hyp.id, sig))
    if g is None:
        st.root_groups[(hyp.id, sig)] = {'channel': ch, 'first': start, 'second': None, 'last': start,
                                         'gaps': set(), 'places': 1, 'det': None, 'off_step': False,
                                         # v6.17x change 45x: the open run of unobserved steps
                                         'unobserved_start': None, 'unobserved_end': None,
                                         'unobserved_steps': 0, 'unobserved_ch': None}
    else:
        pending_came(engine, g, ch)                        # v6.18x change 47x
        if start != g['last']:
            g['gaps'].add(start - g['last'])
            if g['second'] is None:
                g['second'] = start
            elif (start - g['last']) % (g['second'] - g['first']) != 0:
                g['off_step'] = True                   # v6.16x change 42p: this place is not on the step
            g['last'] = start
            g['places'] += 1
        g['channel'] = ch


def hold(engine, kind, obj, oid):
    """A point pattern comes into the store (a node, a part, or the mechanism of a channel)."""
    s = obj.mechanism if kind == 'channel' else obj.structure
    if s.op != 'point' or not s.params['at'] or oid in engine.held:
        return
    engine.held[oid] = (kind, obj)
    engine.held_at[oid] = len(engine.held_list)
    engine.held_list.append(oid)
    engine.new_patterns.append(oid)
    if kind != 'part':
        shape = shape_of(s.params['at'])
        engine.held_shape[oid] = shape
        engine.shape_holders.setdefault(shape, {})[oid] = s.params['at'][0]
        engine.dirty_shapes[shape] = True


def unhold(engine, oid):
    """A point pattern leaves: it was rewritten, or its node was retired."""
    if oid not in engine.held:
        return
    del engine.held[oid]
    i = engine.held_at.pop(oid)
    last = engine.held_list.pop()
    if last != oid:
        engine.held_list[i] = last
        engine.held_at[last] = i
    shape = engine.held_shape.pop(oid, None)
    if shape is not None:
        engine.shape_holders[shape].pop(oid, None)


def find_moved_part(engine, R, span):
    """v6.9 change 23. The sent text, as prose: "if detect_structure fails,
    the engine can iterate through known standing parts, generate them, and
    compute lag_energy against the residual. If lag_energy hits 0 at lag k,
    it has found a positional match: Structure('ref', {'node': known_id,
    'offset': k})". The code is Claude's. The match is exact, and the
    offset is the turn that the sent RefOp applies."""
    n = len(R)
    # v6.15x change 40x (Turtle's proposal): not every standing node.
    #   serial  the SERIAL_WINDOW nodes made last
    #   sample  SAMPLE of the other nodes, at random
    # They are tried in the order made.
    nodes = engine.nodes_in_order
    older = max(0, len(nodes) - SERIAL_WINDOW)
    tried = set(range(older, len(nodes)))
    tried.update(engine.rng.sample(range(older), min(SAMPLE, older)))
    for k_node in sorted(tried):
        h = nodes[k_node]
        if h.status not in (Status.ACTIVE, Status.BOUNDED):
            continue
        targets = [(None, h.structure)] + [(k, c) for k, c in enumerate(h.structure.children)]
        for part_no, target in targets:
            # v6.10 change 30: the same search, for a move along the stream.
            # Tried for a period part: one turn of its motif covers every move.
            if target.op != 'period' or not isinstance(target.params['motif'], str):
                continue
            for k in range(len(target.params['motif'])):
                if generate(target, Span(span.start - k, n), engine.log) == R:
                    return Structure('ref', {'node': h.id, 'part': part_no, 'offset': k})
    return None


def handle_break(engine, hyp, span, actual, precomputed_residual=None):
    log_record(engine.store, hyp.id, 'BREAK', (span.start, span.length), span.start)
    hyp.ledger.breaks.append(span)

    # v6.8 change 21: the residual of this root may be handed in
    R = precomputed_residual if precomputed_residual is not None \
        else residual(hyp.structure, span, engine.log)

    # 1. Seek structure in the residual FIRST.
    X = detect_structure(R, span.start)

    if X is not None and compresses(X, [span]):
        # We found a structure in the break, but we've only seen it ONCE.
        # Do not call it a "one-off". Call it an OBSERVED UNKNOWN.
        cid = 'CH_%d' % len(engine.store.channels)
        X = canonical(X)                                       # v6.7 change 15
        ch = Channel(
            id=cid,
            kind=ChannelKind.OBSERVED_UNKNOWN,
            mechanism=link_parts(engine, X),                   # v6.7 change 17
            observed_count=1,
            span=span,
            signature=mechanism_signature(X)
        )
        engine.store.channels[cid] = ch
        hyp.channels.append(ch)
        engine.store.signature_starts[ch.signature].add(span.start)      # v6.13c change 36
        note_channel(engine, hyp, ch)                                    # v6.15x change 39x
        hold(engine, 'channel', ch, cid)                                 # v6.15x change 39x

        # The parent hypothesis is BOUNDED (it failed here), but not retired.
        hyp.status = Status.BOUNDED
        log_record(engine.store, hyp.id, 'OBSERVED_UNKNOWN', cid, span.start)
        return hyp

    # 2. No structure in the residual.
    # v6.9 change 23: is the residual a standing part at another place?
    X = find_moved_part(engine, R, span)
    if X is not None:
        cid = 'CH_%d' % len(engine.store.channels)
        ch = Channel(id=cid, kind=ChannelKind.OBSERVED_UNKNOWN, mechanism=X, observed_count=1,
                     span=span, signature=mechanism_signature(X))
        engine.store.channels[cid] = ch
        hyp.channels.append(ch)
        engine.store.signature_starts[ch.signature].add(span.start)      # v6.13c change 36
        note_channel(engine, hyp, ch)                                    # v6.15x change 39x
        hold(engine, 'channel', ch, cid)                                 # v6.15x change 39x
        hyp.status = Status.BOUNDED
        log_record(engine.store, hyp.id, 'OBSERVED_UNKNOWN', cid, span.start)
        log_record(engine.store, cid, 'MOVED_PART_FOUND', serialize(X), span.start)
        return hyp

    # The existing path is kept: the comparison test. A break that nothing
    # explains stays on the bench.
    C = detect_structure(actual, span.start)
    return comparison_test(engine, hyp, [C] if C is not None else [], span)


def count_occurrences(engine, ch):
    """v6.14: O(1) lookup of unique frame starts for this signature."""
    return len(engine.store.signature_starts.get(ch.signature, set()))


def evenly_spaced(positions):
    gaps = {b - a for a, b in zip(positions, positions[1:])}
    return len(positions) >= 2 and len(gaps) == 1


def evaluate_channels(engine):
    """v6.15x change 39x. The rules are the rules of v6.14x. Only the
    channels whose count changed in this frame are looked at: the new
    ones, and the channels of a signature that reaches the floor now.
    The count of a promoted channel is read from its signature when
    the run ends."""
    st = engine.store
    todo = {}
    for ch in st.new_channels:
        total = count_occurrences(engine, ch)
        if total >= FLOOR:
            if ch.signature not in st.signature_promoted:
                st.signature_promoted.add(ch.signature)
                for c in st.signature_group[ch.signature]:
                    if c.kind == ChannelKind.OBSERVED_UNKNOWN:
                        todo[c.id] = c
            else:
                todo[ch.id] = ch
        else:
            for c in st.signature_group[ch.signature]:
                c.observed_count = total
    st.new_channels = []

    for ch_id in sorted(todo, key=number_of):              # the order of the full walk
        ch = todo[ch_id]
        total_occurrences = count_occurrences(engine, ch)
        ch.observed_count = total_occurrences
        # Spacing only determines the channel kind, not structural validity
        even = len(st.signature_group[ch.signature]) >= 2 and len(st.signature_gaps[ch.signature]) == 1
        ch.kind = ChannelKind.DETERMINISTIC if even else ChannelKind.STOCHASTIC
        if even:
            root = st.channel_root[ch.id]
            g = st.root_groups[(root, ch.signature)]
            if g['det'] is None:
                st.root_due[root].append(ch.signature)
            if g['det'] is None or number_of(ch.id) < g['det']:
                g['det'] = number_of(ch.id)
        log_record(engine.store, ch_id, 'PROMOTED_TO_CHANNEL', total_occurrences, 0)

        # Attempt graduation to a node at ANY spacing
        if ch.signature not in engine.graduated:
            engine.graduated.add(ch.signature)
            spans = sorted((c.span for c in st.signature_group[ch.signature]), key=lambda sp: sp.start)

            # Run detection on the first occurrence's span
            S = detect_structure(engine.log.read(spans[0]), spans[0].start)
            if S is not None and regenerates_exactly(S, spans, engine.log) and compresses(S, spans):
                hid = engine.new_hypothesis(S, spans)
                log_record(engine.store, hid, 'GRADUATED', ch_id, spans[0].start)


# ------------------------------------------------------------
# 8. COMPARISON TEST (supersede / compete / fail)
# ------------------------------------------------------------
def spans_regenerated(structure, engine):
    return {sp for sp in engine.frames if generate(structure, sp, engine.log) == engine.log.read(sp)}


def comparison_test(engine, incumbent, challengers, break_evidence):
    a = spans_regenerated(incumbent.structure, engine) if incumbent else set()

    for challenger in challengers:
        b = spans_regenerated(challenger, engine)

        # 1. SUPERSEDE: Covers more, or covers the same but is strictly shorter
        if b >= a and break_evidence in b:
            incumbent_len = description_length(incumbent.structure) if incumbent else float('inf')
            challenger_len = description_length(challenger)

            # v6.5 change 8 (Turtle's correction): same spans and a shorter
            # description is NOT supersession. It is decomposition with
            # containment. The shorter structure is recorded as a child of
            # the longer one. The parent is not retired. Both stay active.
            if b == a and challenger_len < incumbent_len:
                hid = engine.new_hypothesis(challenger, [sp for sp in engine.frames if sp in b])
                if incumbent:
                    engine.store.lineage.append((incumbent.id, hid, 'CONTAINS'))
                    engine.store.contained.add(hid)                      # v6.15x change 39x
                    engine.store.children[incumbent.id].append(hid)      # v6.15x change 39x
                    engine.store.hypotheses[hid].parent_id = incumbent.id
                    log_record(engine.store, incumbent.id, 'DECOMPOSED', hid, break_evidence.start)
                return engine.store.hypotheses[hid]

            # Original supersede logic (covers strictly more)
            if b > a or (b == a and challenger_len < incumbent_len):
                # (existing supersede logic, kept)
                hid = engine.new_hypothesis(challenger, [sp for sp in engine.frames if sp in b])
                if incumbent:
                    incumbent.status = Status.RETIRED
                    unhold(engine, incumbent.id)                         # v6.15x change 39x
                    engine.store.lineage.append((incumbent.id, hid, 'SUPERSEDED_BY'))
                    engine.store.hypotheses[hid].parent_id = incumbent.id
                    log_record(engine.store, incumbent.id, 'SUPERSEDED', hid, break_evidence.start)
                return engine.store.hypotheses[hid]                      # SUPERSEDE

        # 2. COMPETE / FAIL (existing logic, kept)
        if not (b <= a):
            hid = engine.new_hypothesis(challenger, [sp for sp in engine.frames if sp in b])
            if incumbent:
                incumbent.status = Status.BOUNDED
                incumbent.boundaries.append((break_evidence.start, hid))
                log_record(engine.store, incumbent.id, 'BOUNDARY', hid, break_evidence.start)
            return 'BOTH'                                            # COMPETE -> partition
        log_record(engine.store, 'discard', 'DISCARD', serialize(challenger), break_evidence.start)   # FAIL
    engine.store.bench.append(('break', (break_evidence.start, break_evidence.length)))
    if incumbent:
        incumbent.status = Status.BOUNDED
    return incumbent


# ------------------------------------------------------------
# 10. REPROCESS OUTPUTS (v6.4 change 7, Claude's, from the spec:
# "the engine reprocesses outputs")
# Each standing hypothesis has its own output put through the
# difference step, once. If that gives a shorter structure that
# regenerates everything the hypothesis holds, the pair goes to the
# comparison test, which decides and writes the record.
# ------------------------------------------------------------
def reprocess_outputs(engine, frame):
    for hyp in list(engine.store.hypotheses.values()):
        if hyp.status in (Status.RETIRED, Status.PART) or hyp.id in engine.reprocessed or not hyp.evidence:
            continue
        engine.reprocessed.add(hyp.id)
        sp = hyp.evidence[0]
        out = generate(hyp.structure, sp, engine.log)
        X = difference_at_a_lag(out, sp.start)
        if X is not None and description_length(X) < description_length(hyp.structure) \
                and regenerates_exactly(X, hyp.evidence, engine.log):
            comparison_test(engine, hyp, [X], frame.span)


# ------------------------------------------------------------
# 11. PLACEHOLDER INTERROGATION (bind / sharpen)
# ------------------------------------------------------------
def interrogate(engine, ph, candidate_id):
    cand = engine.store.hypotheses[candidate_id]
    sp = Span(*ph.bracket['span'])
    R = residual(cand.structure, sp, engine.log)
    missing = sum(R)

    if missing:
        # (as sent the format read "% %d", which raises an error; written "%d")
        ph.constraints.append(Constraint('not %s (%d of %d bits wrong)' % (cand.structure.op, missing, sp.length), candidate_id))
        return 'UNRESOLVED'

    # BIND AND RESOLVE
    ph.status, ph.resolved_as = 'RESOLVED', candidate_id
    engine.store.open_unknowns -= 1                    # v6.16x change 43x
    if sp not in cand.evidence:
        cand.evidence.append(sp)
    log_record(engine.store, ph.id, 'RESOLVED', candidate_id, sp.start)

    # FIX: Remove from bench when resolved
    bench_entry = ('unresolved bracket', tuple(ph.bracket['span']))
    if bench_entry in engine.store.bench:
        engine.store.bench.remove(bench_entry)

    return 'RESOLVED'


# ------------------------------------------------------------
# 11b. THE SECONDARY LOOP (v6.10 changes 28 and 29, Claude's translation)
# Turtle, 12-09: "the system should have been able to find this fault
# for itself too" and "that can only be found by identifying the local
# patterns, then comparing the local patterns to each other. you build
# a tree structure, then compare these trees to other trees to see if
# they make a subset within a larger tree."
#
# A local pattern = a list of points that the engine holds: the
# structure of a node, a part, or the mechanism of an observed unknown.
# Its shape = the list with the place taken out (written from 0).
#   MINT     one shape held at FLOOR or more places is a part.
#   COMPARE  each part is put to each held pattern at every lag. Where
#            all of the part's points are in the pattern, the pattern
#            holds that part at that place. A part can hold a part.
#   REWRITE  only when the writing as references is shorter and gives
#            the same bits.
# Change 29 is the same comparison for two period nodes.
# ------------------------------------------------------------
def shape_of(points):
    return tuple(p - points[0] for p in points)


def held_point_patterns(engine):
    out = []
    for h in engine.store.hypotheses.values():
        if h.status != Status.RETIRED and h.structure.op == 'point' and h.structure.params['at']:
            out.append(('part' if h.status == Status.PART else 'node', h, h.id))
    for c in engine.store.channels.values():
        if c.mechanism.op == 'point' and c.mechanism.params['at']:
            out.append(('channel', c, c.id))
    return out


def same_bits(engine, kind, obj, old, new):
    if kind == 'channel':
        spans = [obj.span]
    elif kind == 'part':
        spans = [Span(0, max(old.params['at']) + 1)]
    else:
        spans = list(dict.fromkeys(obj.evidence))
    return all(generate(new, sp, engine.log) == generate(old, sp, engine.log) for sp in spans)


def find_internal_stride(points):
    """v6.11: Check if a list of points has a regular internal stride."""
    if len(points) < 3:
        return None
    deltas = [points[i+1] - points[i] for i in range(len(points)-1)]
    if len(set(deltas)) == 1:
        return deltas[0]  # Regular stride found
    return None


def compare_held_patterns(engine, frame):
    store = engine.store

    # MINT: one shape held at FLOOR or more places is a part
    # v6.15x change 39x: only the shapes whose holders changed in this frame
    # are looked at. The holders of a shape are read from a table.
    cands = []
    for shape in engine.dirty_shapes:
        if shape in engine.part_of_shape:
            continue
        holders = engine.shape_holders.get(shape, {})
        where = set(holders.values())
        if len(where) < FLOOR:
            continue
        cands.append((min(rank_of(o) for o in holders), shape, where))
    engine.dirty_shapes = {}
    cands.sort(key=lambda c: c[0])                         # the order of the full walk
    minted_now = []
    for _, shape, where in cands:
        P = Structure('point', {'at': list(shape)})
        spans = [engine.frames[k] for k in sorted({w // FRAME for w in where})]
        if not compresses(P, spans):
            continue
        hid = 'HYP_%d' % len(store.hypotheses)
        store.hypotheses[hid] = Hypothesis(id=hid, structure=P, context_sig='', evidence=spans, status=Status.PART)
        engine.part_of_shape[shape] = hid
        engine.parts_in_order.append((shape, hid))
        engine.nodes_in_order.append(store.hypotheses[hid])
        log_record(store, hid, 'MINTED_PART', sorted(where), frame.span.start)
        hold(engine, 'part', store.hypotheses[hid], hid)
        minted_now.append((shape, hid))

    # v6.11x change 31x [Claude's form of the sent piece]: the stride is
    # recorded always. The part is written as "one point, every `stride`
    # bits, `marks` times" only when that is shorter and gives the same bits.
    for shape, pid in minted_now:                          # v6.15x: a part is looked at when it is minted
        points = list(shape)
        stride = find_internal_stride(points)
        if stride is not None and pid not in engine.ordered_parts:
            engine.ordered_parts.add(pid)
            part = store.hypotheses[pid]
            log_record(store, pid, 'INTERNAL_ORDER', {'stride': stride, 'marks': len(points)}, frame.span.start)
            new_struct = Structure('period', {'motif': Structure('point', {'at': [0]}), 'length': stride,
                                              'phase': 0, 'cycles': len(points)})
            if part.structure.op == 'point' and description_length(new_struct) < description_length(part.structure) \
                    and same_bits(engine, 'part', part, part.structure, new_struct):
                log_record(store, pid, 'REWRITTEN_INTERNAL_ORDER',
                           (description_length(part.structure), description_length(new_struct)), frame.span.start)
                part.structure = new_struct
                unhold(engine, pid)                            # v6.15x change 39x

    # COMPARE: parts are put to held patterns at every lag
    # v6.15x change 40x (Turtle's proposal): not every part to every held
    # pattern in every frame.
    #   direct  the patterns that came in this frame, and the holders of a
    #           shape that was minted now
    #   sample  SAMPLE other held patterns at random, for reprocessing
    #   serial  the parts tried are the SERIAL_WINDOW parts minted last,
    #           and SAMPLE older parts at random
    ids = set(engine.new_patterns)
    for shape, pid in minted_now:
        ids.update(engine.shape_holders.get(shape, {}))
    n_held = len(engine.held_list)
    for k in engine.rng.sample(range(n_held), min(SAMPLE, n_held)):
        ids.add(engine.held_list[k])
    engine.new_patterns = []
    targets = [engine.held[o] + (o,) for o in sorted((o for o in ids if o in engine.held), key=rank_of)]
    newest = engine.parts_in_order[-SERIAL_WINDOW:]
    older = engine.parts_in_order[:-SERIAL_WINDOW]
    pick = [older[k] for k in sorted(engine.rng.sample(range(len(older)), min(SAMPLE, len(older))))] + newest
    parts = sorted(pick, key=lambda x: -len(x[0]))                              # larger parts first
    for kind, obj, oid in targets:
        old = obj.mechanism if kind == 'channel' else obj.structure
        remaining = set(old.params['at'])
        pieces = []
        for shape, pid in parts:
            if pid == oid:
                continue
            for b in sorted(remaining):
                if b in remaining and all((b + p) in remaining for p in shape):
                    pieces.append((pid, b))
                    remaining -= {b + p for p in shape}
        if not pieces:
            continue
        link = (oid, tuple(pieces))
        if link not in engine.part_links:
            engine.part_links.add(link)
            for pid in dict.fromkeys(p for p, _ in pieces):
                if (oid, pid) not in engine.holds_links:           # v6.15x change 39x: a set, not a walk of the lineage
                    engine.holds_links.add((oid, pid))
                    store.lineage.append((oid, pid, 'HOLDS_PART'))
            log_record(store, oid, 'HOLDS_PART', {'parts_at': pieces, 'points_left_over': len(remaining)}, frame.span.start)
        # REWRITE: each piece is the part, moved along the stream to its place
        items = [Structure('ref', {'node': pid, 'part': None, 'offset': k}) for pid, k in pieces]
        if remaining:
            items.append(Structure('point', {'at': sorted(remaining)}))
        new = items[0]
        for it in items[1:]:
            new = Structure('xor', {}, [new, it])
        if description_length(new) < description_length(old) and same_bits(engine, kind, obj, old, new):
            if kind == 'channel':
                obj.mechanism = new
            else:
                obj.structure = new
            unhold(engine, oid)                                # v6.15x change 39x
            log_record(store, oid, 'REWRITTEN', (description_length(old), description_length(new)), frame.span.start)

    # change 29: two period nodes whose motifs are the same bits, turned
    nodes = [h for h in store.hypotheses.values()
             if h.status in (Status.ACTIVE, Status.BOUNDED, Status.IN_COMPARISON)
             and h.structure.op == 'period' and isinstance(h.structure.params['motif'], str)]
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            if (a.id, b.id) in engine.compared_periods:
                continue
            engine.compared_periods.add((a.id, b.id))
            ma, mb = a.structure.params['motif'], b.structure.params['motif']
            if len(ma) != len(mb) or ma == mb:
                continue
            j = (ma + ma).find(mb)
            if j < 0:
                continue
            k = (len(ma) - j) % len(ma)
            new = Structure('ref', {'node': a.id, 'part': None, 'offset': k})
            store.lineage.append((b.id, a.id, 'MOVED_FROM'))
            log_record(store, b.id, 'SAME_AS_MOVED', (a.id, k), frame.span.start)
            if description_length(new) < description_length(b.structure) and same_bits(engine, 'node', b, b.structure, new):
                log_record(store, b.id, 'REWRITTEN', (description_length(b.structure), description_length(new)), frame.span.start)
                b.structure = new


# ------------------------------------------------------------
# 12. GAP-DRIVEN NAVIGATION (v6.5 changes 10 and 11, Turtle's correction)
# The tree is a multi-resolution map. A frame is put to the shallowest
# node first. If that node rebuilds the frame, the gap is closed and
# the nodes under it are not consulted. Descend only while the gap
# stays open.
# ------------------------------------------------------------
def contained_children(engine, hyp):
    # v6.15x change 39x: read from the table, not from a walk of the lineage
    return [engine.store.hypotheses[c] for c in engine.store.children.get(hyp.id, ())
            if engine.store.hypotheses[c].status != Status.RETIRED]


def peek(engine, hyp, span, actual):
    """True if this node or a node under it rebuilds the span. Changes nothing."""
    if generate(hyp.structure, span, engine.log) == actual:
        return True
    return any(peek(engine, k, span, actual) for k in contained_children(engine, hyp))


def extent(structure, log):
    """(first position, one past the last position) where the structure
    can write a 1, or None when it has no ends."""
    op = structure.op
    if op == 'point':
        at = structure.params['at']
        return (min(at), max(at) + 1) if at else (0, 0)
    if op == 'period':
        cycles = structure.params.get('cycles')
        if cycles is None:
            return None
        motif = structure.params['motif']
        m = structure.params['length'] if isinstance(motif, Structure) else len(motif)
        ph = structure.params.get('phase', 0)
        return (-ph, m * cycles - ph)
    if op == 'ref':
        if structure.params.get('invert'):
            return None
        node = log.nodes[structure.params['node']]
        k = structure.params.get('part')
        e = extent(node.structure if k is None else node.structure.children[k], log)
        off = structure.params.get('offset', 0)
        return None if e is None else (e[0] + off, e[1] + off)
    if op == 'xor':
        es = [extent(c, log) for c in structure.children]
        if any(e is None for e in es):
            return None
        return (min(e[0] for e in es), max(e[1] for e in es))
    return None                                   # const: no ends


def navigate(engine, hyp, span, actual, depth=0):
    """True if this node, or a node under it, rebuilds the span."""
    engine.nav['nodes_tested'] += 1
    pred = generate(hyp.structure, span, engine.log)

    if pred == actual:
        # v6.11x change 33x [Claude's, in place of the sent test "wrote at
        # least one 1"]: the frame is evidence when it lies inside the
        # node's extent. A const and a period have no ends. A list of
        # points ends at its last point.
        e = extent(hyp.structure, engine.log)
        if e is None or (e[0] < span.start + span.length and span.start < e[1]):
            hyp.ledger.confirmations += 1
            hyp.ledger.last_verified = span.start
            hyp.evidence.append(span)
        return True
    kids = contained_children(engine, hyp)
    if kids:
        engine.nav['descents'] += 1
    for k in kids:
        if navigate(engine, k, span, actual, depth + 1):
            # a deeper level closes the gap this level left open
            hyp.ledger.breaks.append(span)
            hyp.status = Status.BOUNDED
            log_record(engine.store, hyp.id, 'BREAK', (span.start, span.length), span.start)
            engine.nav['gap_closed_by_a_deeper_node'] += 1
            return True
    if depth > 0:
        # a contained node that fails too: the fact is recorded; the
        # shallowest node handles the break
        hyp.ledger.breaks.append(span)
        log_record(engine.store, hyp.id, 'BREAK', (span.start, span.length), span.start)
    return False


def functional_level(engine, span):
    """Query: the shallowest standing node that rebuilds the span."""
    actual = engine.log.read(span)
    contained = {c for (p, c, kind) in engine.store.lineage if kind == 'CONTAINS'}
    level = [h for h in engine.store.hypotheses.values()
             if h.id not in contained and h.status not in (Status.RETIRED, Status.PART)]
    while level:
        for h in level:
            pred = bytearray(generate(h.structure, span, engine.log))
            for ch in h.channels:
                if ch.span == span:
                    pred = bytearray(x ^ y for x, y in zip(pred, generate(ch.mechanism, span, engine.log)))
            if bytes(pred) == actual:
                return h.id
        level = [k for h in level for k in contained_children(engine, h)]
    return None


# ------------------------------------------------------------
# 13. EXPORT (knowledge + structured ignorance)
# ------------------------------------------------------------
def compile_knowledge_tree(store):
    """v6.5 change 9: a derived view that walks the lineage. A node that
    CONTAINS another shows it nested: the multi-resolution map. A node
    that was SUPERSEDED_BY another shows that as history."""
    contained = {c for (p, c, kind) in store.lineage if kind == 'CONTAINS'}

    def walk(h):
        return {'id': h.id, 'structure': serialize(h.structure), 'status': h.status,
                'description_characters': description_length(h.structure),
                'ledger': {'confirmations': h.ledger.confirmations, 'breaks': len(h.ledger.breaks)},
                'channels': [c.id for c in h.channels],
                'superseded_by': [c for (p, c, kind) in store.lineage if p == h.id and kind == 'SUPERSEDED_BY'],
                'contains': [walk(store.hypotheses[c]) for (p, c, kind) in store.lineage
                             if p == h.id and kind == 'CONTAINS']}
    return [walk(h) for h in store.hypotheses.values() if h.id not in contained]


def export_waiting_register(store):
    out = [{'id': ph.id, 'required_by': ph.required_by,
            'shape': [c.requirement for c in ph.constraints], 'bracket': ph.bracket}
           for ph in store.waiting if ph.status == 'UNRESOLVED']
    # v6.6: observed unknowns that are not yet classified are open questions too
    for h in store.hypotheses.values():
        for ch in h.channels:
            if ch.kind == ChannelKind.OBSERVED_UNKNOWN:
                out.append({'id': ch.id, 'required_by': 'break of ' + h.id,
                            'shape': ['observed %d time(s); not classified' % ch.observed_count,
                                      short(ch.mechanism)],
                            'bracket': {'span': (ch.span.start, ch.span.length)}})
    return out


# ------------------------------------------------------------
# 13b. DEDUCE (v6.13 change 35)
# ------------------------------------------------------------
# Turtle, 2026-12-09: "deduce is just the frame decomposition rebuild
# but timestep +1 instead of now." And: "you basically just do an
# overlay and do a bit comparison there."
#
# The frame decomposition rebuild is what Engine.rebuild() does for a
# frame that was read: the structure of the node, XOR the sightings
# on the node in that frame. deduce() does the same for the frame
# that is not read yet. When that frame comes, overlay() lays it over
# the expected frame and compares the bits.
#
# [Claude's decisions]
#   a. One timestep is one frame of the main loop.
#   b. Every root node writes its own expected frame.
#   c. The sightings in the rebuild at timestep +1: a DETERMINISTIC
#      channel (even steps) is due one step after its last sighting.
#   d. The bits of a due sighting: a mechanism with no ends (extent()
#      gives None) is continued over the next frame. A mechanism
#      with ends is written one step later.
#   e. overlay() records the comparison. It changes nothing else.
def due_sightings(engine, hyp, nxt):
    """The DETERMINISTIC sightings on this node that are due in the span
    `nxt`. Returns [(the last sighting, how far after it, in bits)].
    v6.15x change 39x: read from the record of each signature on this node.
    v6.16x change 42p (Turtle: "unobserved means still pending. not
    failed." and "it does not translate or limit the prediction"): a
    sighting stays due at every step after its last sighting, until it is
    seen. A sighting that came a whole number of steps after the one
    before it keeps the channel on its step."""
    st = engine.store
    out = []
    for sig in st.root_due.get(hyp.id, ()):
        g = st.root_groups[(hyp.id, sig)]
        if g['places'] < 2 or g['off_step']:
            continue
        step = g['second'] - g['first']
        ahead = nxt.start - g['last']
        if ahead > 0 and ahead % step == 0:
            out.append((g['det'], g['channel'], ahead))
    out.sort(key=lambda t: t[0])                           # the order of the full walk
    return [(ch, ahead) for _, ch, ahead in out]


def rebuild_frame(engine, hyp, span, sightings):
    """The frame decomposition rebuild: the node, XOR the sightings."""
    pred = bytearray(generate(hyp.structure, span, engine.log))
    for ch, step in sightings:
        if extent(ch.mechanism, engine.log) is None:
            x = generate(ch.mechanism, span, engine.log)                                   # no ends: continued
        else:
            x = generate(ch.mechanism, Span(span.start - step, span.length), engine.log)   # ends: written `step` bits later
        pred = bytearray(p ^ q for p, q in zip(pred, x))
    return bytes(pred)


def deduce(engine, frame):
    """The frame decomposition rebuild, at timestep +1."""
    nxt = Span(frame.span.start + frame.span.length, FRAME)
    contained = engine.store.contained                  # v6.15x change 39x: the table
    engine.expected = {}
    for h in engine.get_matching(frame):
        if h.id in contained:
            continue
        due = due_sightings(engine, h, nxt)
        engine.expected[h.id] = (nxt, rebuild_frame(engine, h, nxt, due), [c.id for c, _ in due])


def close_unobserved_span(engine, g):
    """v6.17x change 45x: one line for a run of unobserved steps of one sighting."""
    log_record(engine.store, g['unobserved_ch'], 'UNOBSERVED_SPAN',
               {'start': g['unobserved_start'], 'end': g['unobserved_end'], 'steps': g['unobserved_steps']},
               g['unobserved_end'])
    g['unobserved_start'] = None
    g['unobserved_end'] = None


def overlay(engine, frame, actual):
    """The frame that came, laid over each expected frame. A bit comparison."""
    for hid, (span, pred, due) in engine.expected.items():
        if span != frame.span:
            continue
        absent = sum(1 for p, a in zip(pred, actual) if p == 1 and a == 0)
        extra = sum(1 for p, a in zip(pred, actual) if p == 0 and a == 1)
        engine.nav['expected_frames'] += 1
        if absent + extra == 0:
            engine.nav['expected_frames_exact'] += 1
        # v6.18, the sent text: replacing the immediate log_record for DEDUCED
        deduced_record = {
            'ones_expected': sum(pred),
            'sightings_due': due,
            'expected_but_absent': absent,
            'present_but_not_expected': extra
        }

        last = engine.last_deduced.get(hid)
        if last and last['record'] == deduced_record:
            # Extend the span
            last['end'] = frame.span.start
            last['steps'] += 1
        else:
            # Flush the previous span if it exists
            if last:
                log_record(engine.store, hid, 'DEDUCED_SPAN',
                           {**last['record'], 'start': last['start'], 'end': last['end'], 'steps': last['steps']},
                           last['end'])
            # Start a new span
            engine.last_deduced[hid] = {
                'record': deduced_record,
                'start': frame.span.start,
                'end': frame.span.start,
                'steps': 1
            }
        # (v6.16x change 42x wrote one UNOBSERVED line here for every such frame.)
        # handle_break() is not called here. The main loop's break step takes
        # what came, once. (An exact frame with a due sighting is recorded as
        # a sighting by rule 37x, in the main loop.)
        # v6.17x change 45x: the UNOBSERVED lines of one sighting are joined
        # into one span. A step where the sighting was due and the frame
        # diverged opens or extends the span. The span is closed and
        # written when the sighting is due and the frame comes as
        # expected. (The two counts of each frame are in the DEDUCED line.)
        for ch_id in due:
            g = engine.store.root_groups.get((hid, engine.store.channels[ch_id].signature))
            if g is None:
                continue
            if absent + extra:
                if g['unobserved_start'] is None:
                    g['unobserved_start'] = frame.span.start
                    g['unobserved_steps'] = 0
                g['unobserved_end'] = frame.span.start
                g['unobserved_steps'] += 1
                g['unobserved_ch'] = ch_id
            elif g['unobserved_start'] is not None:
                close_unobserved_span(engine, g)


# ------------------------------------------------------------
# 14. MAIN ENGINE LOOP
# ------------------------------------------------------------
class Engine:
    def __init__(self):
        self.log = BitLog()
        self.store = Store()
        self.frames = []                 # spans seen, in order
        self.reprocessed = set()         # hypotheses whose output has been reprocessed
        self.nav = {'nodes_tested': 0, 'descents': 0, 'gap_closed_by_a_deeper_node': 0,
                    'expected_frames': 0, 'expected_frames_exact': 0}      # v6.13
        self.expected = {}               # root id -> (span, expected bits, sightings due) (v6.13)
        self.graduated = set()           # signatures that became a node (v6.7)
        self.part_of_shape = {}          # shape -> id of the minted part (v6.10)
        self.part_links = set()          # (pattern, parts at places) already recorded (v6.10)
        self.compared_periods = set()    # pairs of period nodes already compared (v6.10)
        self.ordered_parts = set()       # parts whose inner order was looked at (v6.11x)
        # v6.15x change 39x: tables for direct lookups
        self.held = {}                   # id -> (kind, object): the point patterns held now
        self.held_list = []              # the same ids in a list, for a random choice
        self.held_at = {}                # id -> its place in held_list
        self.held_shape = {}             # id -> its shape (nodes and channels, not parts)
        self.shape_holders = {}          # shape -> {id: first point}
        self.dirty_shapes = {}           # shapes whose holders changed in this frame
        self.new_patterns = []           # the point patterns that came in this frame
        self.parts_in_order = []         # (shape, part id), in the order minted
        self.nodes_in_order = []         # every node and part, in the order made
        self.holds_links = set()         # (pattern, part) pairs that are in the lineage
        self.rng = random.Random(0)      # the engine's own generator, fixed start: a run can be repeated
        self.last_deduced = {}  # hid -> {'record': dict, 'start': int, 'end': int, 'steps': int}   (v6.18, as sent)
        self.log.nodes = self.store.hypotheses   # so a reference can be followed (v6.7)

    def new_hypothesis(self, structure, evidence):
        # v6.9: Check for existing canonical form
        # [REPAIR, Claude's] As sent: canonical(link_parts(self, structure)).
        # link_parts looks each part up in an index that holds the written
        # form from position 0. Called before canonical() it finds nothing,
        # and the new node holds no reference. The v6.7 order is kept. The
        # check reads both forms: parts written out, and parts as references.
        written_out = canonical(structure)
        canon_struct = link_parts(self, written_out)
        forms = {structure_address(written_out), structure_address(canon_struct)}

        # Look for an existing active node with this exact structure
        for hid, hyp in self.store.hypotheses.items():
            if hyp.status not in (Status.RETIRED, Status.PART) and structure_address(hyp.structure) in forms:
                # Merge evidence, do not create a new node
                for sp in evidence:
                    if sp not in hyp.evidence:
                        hyp.evidence.append(sp)
                return hid  # Return existing ID

        # If not found, create new
        hid = 'HYP_%d' % len(self.store.hypotheses)
        sig = content_address(self.log.read(evidence[0])) if evidence else ''
        self.store.hypotheses[hid] = Hypothesis(id=hid, structure=canon_struct, context_sig=sig,
                                                evidence=list(evidence))
        self.nodes_in_order.append(self.store.hypotheses[hid])           # v6.15x change 39x
        hold(self, 'node', self.store.hypotheses[hid], hid)              # v6.15x change 39x
        log_record(self.store, hid, 'PROPOSED', serialize(canon_struct), evidence[0].start if evidence else 0)
        return hid

    def perceive(self, bits):
        """[CORE fill] fixed frames of FRAME bits. Chunking is not searched."""
        for i in range(0, len(bits), FRAME):
            chunk = bits[i:i + FRAME]
            span = Span(len(self.log.bits), len(chunk))
            self.log.append(chunk)
            self.frames.append(span)
            yield Frame(span=span, signature=content_address(chunk), role='frame')

    def get_matching(self, frame):
        return [h for h in self.store.hypotheses.values()
                if h.status in (Status.ACTIVE, Status.BOUNDED, Status.IN_COMPARISON)]

    def run(self, bits):
        # v6.18s change 48s: the loop body is step(), the end-of-stream lines are finish()
        for frame in self.perceive(bits):
            self.step(frame)
        return self.finish()

    def step(self, frame):
        """The work for one frame (v6.18s change 48s: the body of the loop of run(), word for word)."""
        active = self.get_matching(frame)
        contained = self.store.contained                # v6.15x change 39x: the table
        roots = [h for h in active if h.id not in contained]

        actual = self.log.read(frame.span)
        overlay(self, frame, actual)                 # v6.13 change 35: the bit comparison
        closers = [h for h in roots if peek(self, h, frame.span, actual)]

        # v6.12x change 34x [Claude's form of the sent change]: a standing
        # root always takes a break. A provisional root takes it only when
        # its residual has structure (the break is then an observed
        # unknown). When its residual has no structure it takes nothing
        # and stays provisional, and focus() runs on the frame.
        takers = []
        if not closers:
            for hyp in roots:
                if hyp.status == Status.IN_COMPARISON:
                    X = detect_structure(residual(hyp.structure, frame.span, self.log), frame.span.start)
                    if X is None or not compresses(X, [frame.span]):
                        continue
                takers.append(hyp)

        if closers:
            for hyp in closers:
                navigate(self, hyp, frame.span, actual)
                if hyp.status == Status.IN_COMPARISON and len(hyp.evidence) >= FLOOR:
                    hyp.status = Status.ACTIVE
                    log_record(self.store, hyp.id, 'REACHED_FLOOR', len(hyp.evidence), frame.span.start)

            # v6.14x change 37x [Claude's form of the sent change]: a root
            # whose expected frame held a due sighting, and whose expected
            # frame came exactly, records that sighting here too. (When no
            # root rebuilds the frame, the root takes the break below and
            # the sighting is recorded there, once.)
            closed = {h.id for h in closers}
            for hyp in roots:
                exp = self.expected.get(hyp.id)
                if hyp.id not in closed and exp and exp[0] == frame.span and exp[2] and exp[1] == actual:
                    handle_break(self, hyp, frame.span, actual)

        elif takers:
            for hyp in takers:
                navigate(self, hyp, frame.span, actual)
                R = residual(hyp.structure, frame.span, self.log)
                handle_break(self, hyp, frame.span, actual, precomputed_residual=R)

        else:
            # No root takes the frame. Focus.
            T, covered = focus(self, frame.span)
            if isinstance(T, Placeholder):
                self.store.waiting.append(T)
                self.store.open_unknowns += 1               # v6.16x change 43x
            else:
                ev = [sp for sp in self.frames if covered.start <= sp.start
                      and sp.start + sp.length <= covered.start + covered.length]
                hid = self.new_hypothesis(T, ev)
                new_hyp = self.store.hypotheses[hid]
                if len(new_hyp.evidence) < FLOOR:
                    new_hyp.status = Status.IN_COMPARISON
                elif new_hyp.status == Status.IN_COMPARISON:
                    new_hyp.status = Status.ACTIVE
                    log_record(self.store, hid, 'REACHED_FLOOR', len(new_hyp.evidence), frame.span.start)

                for ph in self.store.waiting:
                    if ph.status == 'UNRESOLVED':
                        interrogate(self, ph, hid)

        reprocess_outputs(self, frame)
        evaluate_channels(self)
        compare_held_patterns(self, frame)
        deduce(self, frame)                          # v6.13 change 35: the rebuild at timestep +1

    def finish(self):
        """The lines that are written when the stream ends (v6.18s change 48s: moved here from run())."""
        # v6.18, the sent text: at the end of the stream, flush remaining DEDUCED spans
        for hid, last in self.last_deduced.items():
            log_record(self.store, hid, 'DEDUCED_SPAN',
                       {**last['record'], 'start': last['start'], 'end': last['end'], 'steps': last['steps']},
                       last['end'])

        # v6.17x change 45x: the spans that are still open are written when the stream ends
        for g in self.store.root_groups.values():
            if g['unobserved_start'] is not None:
                close_unobserved_span(self, g)

        # v6.15x change 39x: the count of every channel is read from its signature when the run ends
        for ch in self.store.channels.values():
            if ch.signature is not None:
                ch.observed_count = count_occurrences(self, ch)
        return compile_knowledge_tree(self.store), export_waiting_register(self.store)

    def rebuild(self):
        """Run every stored structure forward and compare with the log.
        Returns (bits rebuilt exactly, bits in the log)."""
        ok = 0
        for sp in self.frames:
            actual = self.log.read(sp)
            for h in self.store.hypotheses.values():
                if h.status in (Status.RETIRED, Status.PART):
                    continue
                pred = bytearray(generate(h.structure, sp, self.log))
                for ch in h.channels:
                    if ch.span == sp:
                        x = generate(ch.mechanism, sp, self.log)
                        pred = bytearray(p ^ q for p, q in zip(pred, x))
                if bytes(pred) == actual:
                    ok += sp.length
                    break
        return ok, len(self.log.bits)


# ------------------------------------------------------------
# 15. CALIBRATION (specimens of known structure)
# ------------------------------------------------------------
def to_bits(data: bytes):
    return bytes((byte >> (7 - k)) & 1 for byte in data for k in range(8))


def interleave(a, b):
    return bytes(x for pair in zip(a, b) for x in pair)


def xor_streams(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def flip(data, pos):
    d = bytearray(data)
    d[pos] ^= 0x80
    return bytes(d)


def random_bytes(n, seed=0):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))


def long_period_bits(motif_len=1500, total=16384, seed=1):
    r = random.Random(seed)
    motif = bytes(r.getrandbits(1) for _ in range(motif_len))
    return bytes(motif[i % motif_len] for i in range(total))


def true_xor_composed_bits(total_bits=16384):
    """Generates a bitstream that is the XOR of a 61-bit and a 67-bit period.
    LCM is 4087, which exceeds the 1024-bit frame size, forcing composition detection."""
    # 61-bit motif (arbitrary non-trivial pattern)
    m1 = [1,0,1,1,0,0,1,0,1,0,1,1,1,0,0,1, 1,0,0,1,0,1,1,0,1,0,0,1,1,0,1,0,
          1,1,0,1,0,0,1,1,0,1,0,1,1,0,0,1, 0,1,1,0,1,0,0,1,1,0,1,0,1]
    # 67-bit motif (arbitrary non-trivial pattern)
    # (as sent this list holds 70 entries; m2[i % 67] reads the first 67)
    m2 = [1,1,0,1,0,0,1,1,0,1,0,1,1,0,0,1, 0,1,1,0,1,0,0,1,1,0,1,0,1,1,0,0,
          1,0,1,1,0,0,1,0,1,0,1,1,1,0,0,1, 1,0,0,1,0,1,1,0,1,0,0,1,1,0,1,0,
          1,1,0,1,0,0]

    stream1 = [m1[i % 61] for i in range(total_bits)]
    stream2 = [m2[i % 67] for i in range(total_bits)]

    # XOR them together
    return [a ^ b for a, b in zip(stream1, stream2)]


def two_descriptions_bits(total=16384, seed=2):
    """Claude's specimen: a 63-bit period XOR a 72-bit period. Their joint
    period is 504 bits, which fits inside one 1,024-bit frame. So the
    plain period is found first, and a shorter description exists."""
    r = random.Random(seed)
    a = [r.getrandbits(1) for _ in range(63)]
    b = [r.getrandbits(1) for _ in range(72)]
    return bytes(a[i % 63] ^ b[i % 72] for i in range(total))


def two_descriptions_flip_bits():
    """Claude's specimen: two_descriptions with one bit flipped in frame 8."""
    d = bytearray(two_descriptions_bits())
    d[8 * FRAME + 100] ^= 1
    return bytes(d)


def flips_bits(positions, total=32768):
    """Claude's specimens: zeros with single flipped bits at the listed positions."""
    d = bytearray(total)
    for p in positions:
        d[p] ^= 1
    return bytes(d)


def sphinx_bits(frames_each=8, seed=3):
    """Claude's specimen from Turtle's example. Four sources by absolute
    position: a (61 bits), b (67), c (71), d (73).
    Lion = a XOR b. Human = c XOR d. Sphinx = a XOR d: one part of the
    lion with one part of the human."""
    r = random.Random(seed)
    a, b, c, d = ([r.getrandbits(1) for _ in range(n)] for n in (61, 67, 71, 73))
    n = frames_each * FRAME
    out = bytearray()
    for i in range(3 * n):
        if i < n:
            out.append(a[i % 61] ^ b[i % 67])
        elif i < 2 * n:
            out.append(c[i % 71] ^ d[i % 73])
        else:
            out.append(a[i % 61] ^ d[i % 73])
    return bytes(out)


def animals_bits(schedule, seed=3):
    """Claude's specimens. Six sources by absolute position: a (61 bits),
    b (67), c (71), d (73), e (79), f (83). a to d are the same bits as
    in sphinx_bits. One letter of `schedule` per frame:
    L lion = a XOR b.  H human = c XOR d.  S sphinx = a XOR d.
    R horse = e XOR f (shares no part with the others)."""
    r = random.Random(seed)
    a, b, c, d = ([r.getrandbits(1) for _ in range(n)] for n in (61, 67, 71, 73))
    e, f = ([r.getrandbits(1) for _ in range(n)] for n in (79, 83))
    out = bytearray()
    for k, kind in enumerate(schedule):
        for i in range(k * FRAME, (k + 1) * FRAME):
            if kind == 'L':
                out.append(a[i % 61] ^ b[i % 67])
            elif kind == 'H':
                out.append(c[i % 71] ^ d[i % 73])
            elif kind == 'S':
                out.append(a[i % 61] ^ d[i % 73])
            else:
                out.append(e[i % 79] ^ f[i % 83])
    return bytes(out)


def late_long_period_bits():
    """Claude's specimen: 8 frames of noise, then the 1,500-bit motif for 8 frames."""
    return to_bits(random_bytes(1024, seed=5)) + long_period_bits(total=8 * FRAME)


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


SPECIMENS = {
    'constant':     lambda: to_bits(b'\x00' * 4096),
    'periodic':     lambda: to_bits(b'\xa5' * 2048),
    'interleaved':  lambda: to_bits(interleave(b'\xf0' * 1024, b'\x0f' * 1024)),
    'xor_composed': lambda: to_bits(xor_streams(b'\xcc' * 1024, b'\xaa' * 1024)),
    'single_flip':  lambda: to_bits(flip(b'\x00' * 4096, pos=2048)),
    'random_noise': lambda: to_bits(random_bytes(4096)),            # must bench, not hallucinate
    'long_period':  lambda: long_period_bits(),                     # Claude's: a placeholder resolved later
    'true_xor_composed': lambda: bytes(true_xor_composed_bits()),   # sent by Turtle 12-09: 61-bit XOR 67-bit
    'two_descriptions': lambda: two_descriptions_bits(),            # Claude's: a longer and a shorter true description
    'two_descriptions_flip': lambda: two_descriptions_flip_bits(),  # Claude's: the same with one flipped bit
    'irregular_flips': lambda: flips_bits([3100, 7777, 12345, 18000, 23456, 30001]),      # Claude's
    'regular_flips': lambda: flips_bits([2148 + 4096 * k for k in range(8)]),             # Claude's
    'sphinx': lambda: sphinx_bits(),                                                       # Claude's, from Turtle's example
    'sphinx_uneven': lambda: animals_bits('L' * 8 + 'H' * 8 + 'SSHSHHSHHHSHHHHS'),         # Claude's: sphinx at frames 16, 17, 19, 22, 26, 31
    'lion_human_horse': lambda: animals_bits('L' * 8 + 'H' * 8 + 'R' * 8),                 # Claude's: a third thing with no shared part
    'late_long_period': lambda: late_long_period_bits(),                                   # Claude's: noise first, the long period after
    'complex_mosaic': lambda: complex_mosaic_bits(),                                       # v6.16, as sent: 15 patterns in every frame, shuffled
    'many_parts': lambda: many_parts_bits(),                                               # Claude's: 40 parts, then two parts in one frame
}


def short(s):
    d = serialize(s)
    if d['op'] == 'period' and not isinstance(d['params']['motif'], str):
        return 'period of %d bits, motif = (%s)%s' % (d['params']['length'], short(s.params['motif']),
                                                      (', %d times' % d['params']['cycles']) if d['params'].get('cycles') is not None else '')
    if d['op'] == 'period':
        m = d['params']['motif']
        return 'period, motif %d bits%s' % (len(m), (' ' + m) if len(m) <= 16 else '')
    if d['op'] == 'const':
        return 'const %d' % d['params']['bit']
    if d['op'] == 'point':
        return 'point at %s' % d['params']['at']
    if d['op'] == 'ref':
        p = d['params']
        return 'ref %s%s%s%s' % (p['node'], '' if p.get('part') is None else ' part %d' % p['part'],
                                 ' inverted' if p.get('invert') else '',
                                 ' offset %d' % p['offset'] if p.get('offset') else '')
    return d['op'] + '(' + ', '.join(short(c) for c in s.children) + ')'


def calibrate():
    report = {}
    for name, gen in SPECIMENS.items():
        e = Engine()
        t0 = time.time()
        tree, waiting = e.run(gen())
        ok, total = e.rebuild()
        st = e.store
        desc = sum(description_length(h.structure) for h in st.hypotheses.values() if h.status != Status.RETIRED) \
            + sum(description_length(c.mechanism) for c in st.channels.values())
        report[name] = {
            'bits': total, 'frames': len(e.frames),
            'hypotheses': [{'id': h.id, 'structure': short(h.structure), 'status': h.status,
                            'confirmations': h.ledger.confirmations, 'breaks': len(h.ledger.breaks),
                            'frames_of_evidence': len(h.evidence)} for h in st.hypotheses.values()],
            'channels': [{'id': c.id, 'kind': c.kind, 'mechanism': short(c.mechanism),
                          'span': (c.span.start, c.span.length)} for c in st.channels.values()],
            'placeholders_minted': len(st.placeholders),
            'placeholders_resolved': sum(1 for p in st.placeholders.values() if p.status == 'RESOLVED'),
            'waiting_register_exported': len(waiting),
            'first_waiting_entry': waiting[0] if waiting else None,
            'bench': len(st.bench),
            'bits_rebuilt_exactly': ok,
            'description_characters': desc,
            'seconds': round(time.time() - t0, 2),
        }
    return report


if __name__ == '__main__':
    print(json.dumps(calibrate(), indent=1))
