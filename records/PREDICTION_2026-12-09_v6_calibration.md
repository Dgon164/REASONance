# PREDICTION -- written before the run. 2026-12-09, 19:15. Engine v6.0, first build.

What the run is trying to learn: does the first build of the v6.0
pseudocode recover specimens of known structure, rebuild them bit for
bit from what it stores, hold a single flip as a one-off without
dropping the standing structure, and refuse to find structure in noise.

Specimens: the six in the pseudocode (constant, periodic, interleaved,
xor_composed, single_flip, random_noise) plus one of mine from the
spec's list ("placeholder requiring later resolution"): long_period, a
1,500-bit motif repeated to 16,384 bits.

Claude's decisions, labeled (the fills for the [CORE] stubs):
- One element of the log is one bit. A specimen's bytes enter most
  significant bit first.
- A frame is a fixed span of 1,024 bits. (The spec says chunking is a
  hypothesis. This build does not search it.)
- Description length is counted as the spec writes it: one character
  of the serialized structure against one bit of evidence.
- Operators: const, period, xor (from the spec) and point (mine: ones
  at listed positions, for a one-off event).
- Detection: const; then the smallest exact lag (lag XOR = zero);
  then a short list of points; then one level of "best lag, then look
  for structure in the residual".
- When a single frame shows no structure, the span widens back to the
  first unresolved placeholder and detection runs again.
- Every standing hypothesis is tried on every new frame.
- random_noise uses a fixed seed (0) so the run repeats.
- Not built in this version: coarse views and the downsampled focus
  search, stochastic and deterministic channels, the difference-depth
  loop past one residual level, forward chaining, the rebuild branch
  of placeholder interrogation.

Predictions
V1. constant: one hypothesis, const 0, ACTIVE, 31 confirmations, 0
    breaks. Rebuilt 32,768 of 32,768 bits.
V2. periodic: one hypothesis, period with motif 10100101. Rebuilt
    all bits.
V3. interleaved: one hypothesis, a plain period with a 16-bit motif.
    It is not found as an interleave.
V4. xor_composed: one hypothesis, a plain period with motif 0110. It
    is not found as an XOR of two streams.
V5. single_flip: one hypothesis, const 0, status BOUNDED, 1 break,
    30 confirmations; one one-off channel held to the frame with the
    flip. Rebuilt 32,768 of 32,768 bits.
V6. random_noise: 0 hypotheses. 32 placeholders, all unresolved. 0
    bits rebuilt. Nothing accepted.
V7. long_period: 2 placeholders minted on frames 0 and 1, both
    resolved at frame 2 by one hypothesis with a 1,500-bit motif; 13
    confirmations after that. Rebuilt 16,384 of 16,384 bits.
V8. (Turtle's standing T6) Something no prediction names.

================================================================
Added 19:35, before the v6.1 and v6.2 runs
================================================================
v6.1 = build 1 + the three changes Turtle sent, listed:
  change 1: specimen true_xor_composed (XOR of a 61-bit and a 67-bit
            period, 16,384 bits) added.
  change 2: interrogate() replaced by the sent version: a resolved
            placeholder's entry is removed from the bench.
  change 3: focus() replaced by the sent version: widening is capped
            at MAX_WIDEN_MULTIPLE = 4 frames (4,096 bits).
  Repair, labeled: the sent interrogate() holds a format string with
  "% %d" that raises an error on the sharpen branch; written "%d".
  ARM (to show what change 3 does): build 1 with change 1 only.

W1. The seven earlier specimens come out as before. random_noise
    finishes in under 3 seconds. long_period still resolves at frame
    2 (3,072 bits is inside the cap), and its bench ends empty.
W2. v6.1, true_xor_composed: 16 placeholders, 0 resolved, 0
    hypotheses, 0 bits rebuilt. The composition is not found. The
    cap also stops the plain 4,087-bit period from being found.
W3. ARM (no cap), true_xor_composed: found at frame 7 as ONE plain
    period of 4,087 bits, not as 61 XOR 67. 7 placeholders minted and
    resolved. 8 confirmations. 16,384 bits rebuilt. About 4,130
    characters of description.

v6.2 = v6.1 + one change of mine, from the spec's difference loop:
  change 4: detection gains a step "difference at a lag". For each
            lag L the lag XOR is taken; if that layer has an exact
            period q (simple and not zero), the signal is read as two
            periodic sources of periods L and q; their motifs are
            solved from the bits; the result goes through the normal
            acceptance test. Two sources only.
X1. v6.2, true_xor_composed: found in frame 0 as xor(period 61,
    period 67). 0 placeholders. 15 confirmations. 16,384 bits
    rebuilt. Under 400 characters of description.
X2. v6.2: the other seven specimens come out as in v6.1. Nothing is
    accepted for noise. Noise finishes in under 60 seconds.
X3. Something no prediction names.

================================================================
Added 19:55, before the v6.3 and v6.4 runs
================================================================
v6.3 = v6.2 + the two changes Turtle sent, listed:
  change 5: comparison_test() as sent: a challenger that regenerates
            the same spans with a shorter description supersedes.
            The sent text elides the rest ("existing logic"); the
            existing branches are kept under it unchanged.
  change 6: focus() and get_best_description_length() as sent: the
            widening cap is 2 x the best known description length,
            and not less than one frame. The fixed cap of 4 frames is
            gone. The sent text elides the tail ("rest of focus logic
            remains the same"); the existing tail is kept.
  Specimen two_descriptions is mine (a 63-bit period XOR a 72-bit
  period; their joint period, 504 bits, fits inside one frame). It
  is in v6.3 and v6.4 so the two can be compared.

Reading of the sent code, to be measured:
- focus() runs only when no hypothesis stands. So inside focus the
  "best known description" is always the frame length (1,024), and
  the cap is always 2,048 bits. It does not move.
- comparison_test() is reached only from a break. At a break the
  incumbent has just failed on the evidence, so "covers the exact
  same spans" cannot hold there. Nothing else calls it.

Y1. v6.3, long_period: no longer found. 16 unknowns open, 0 bits
    rebuilt (v6.2: all 16,384 rebuilt). Its 1,500-bit period needs
    3,000 bits; the cap stops at 2,048.
Y2. v6.3: the other seven earlier specimens come out as in v6.2.
Y3. v6.3: over the whole calibration get_best_description_length
    returns 1,024 on every call; comparison_test is called 0 times;
    the compression rule fires 0 times.
Y4. v6.3, two_descriptions: held to the end as one plain period of
    504 bits (about 575 characters). The shorter reading is never
    proposed.

v6.4 = v6.3 + one change of mine, from the spec's "the engine
reprocesses outputs":
  change 7: reprocess_outputs(): each standing hypothesis has its own
            output put through the difference step once. If that
            gives a shorter structure that regenerates everything the
            hypothesis holds, the pair goes to comparison_test (the
            sent rule decides and writes the record).
Z1. v6.4, two_descriptions: the plain 504-bit period is found at
    frame 0 and superseded in the same frame by xor(period 63,
    period 72) through the sent rule: 1 SUPERSEDED_BY_COMPRESSION
    record, 1 lineage entry, the old hypothesis RETIRED and kept.
    Final description about 300 characters. All bits rebuilt.
Z2. v6.4: every other specimen comes out as in v6.3 (long_period
    still not found). No other hypothesis is superseded.
Z3. Something no prediction names.

================================================================
Added 20:20, before the v6.5 run
================================================================
Source: the correction Turtle passed in, "Functional granularity and
the multi-resolution tree". Its four items for v6.5:
  1. the compression rule becomes decomposition with containment;
  2. compile_knowledge_tree() walks the lineage and shows containment;
  3. gap-driven navigation: descend only while the gap stays open;
  4. parent and child both stay active unless evidence breaks the
     parent.

v6.5 = v6.4 + four changes, listed:
  change 8:  in comparison_test(), "same spans, shorter description"
             no longer retires the longer one. The shorter structure
             is recorded as a CHILD of the longer. Both stay ACTIVE.
             Record DECOMPOSED; lineage entry (parent, child,
             CONTAINS).
  change 9:  lineage entries carry their kind: CONTAINS or
             SUPERSEDED_BY. compile_knowledge_tree() walks the lineage
             and nests contained nodes under their parent.
  change 10: gap-driven navigation in the main loop. A frame is put to
             the shallowest node first. If that node rebuilds the
             frame, the gap is closed and the nodes under it are not
             consulted. Only if it fails does the engine descend. If a
             deeper node closes the gap, the parent gets the break.
             If no level closes it, the shallowest node handles the
             break as before.
  change 11: functional_level(engine, span): a query that returns the
             shallowest standing node that rebuilds a span.
Claude's decisions, labeled: the two lineage kinds; a contained node
is not tested while its parent closes the gap; a contained node that
also fails gets the break written in its ledger and the root handles
the break; specimen two_descriptions_flip (two_descriptions with one
bit flipped in frame 8).

P1. two_descriptions: two standing nodes. HYP_0 (period, 504-bit
    motif) ACTIVE, 15 confirmations, and it contains HYP_1 (xor of
    period 63 and period 72) ACTIVE. HYP_1 is not consulted after its
    birth. Nothing is RETIRED. The exported tree nests HYP_1 under
    HYP_0. 1 DECOMPOSED record, 0 SUPERSEDED_BY_COMPRESSION.
P2. two_descriptions_flip: at frame 8 HYP_0 fails, the engine
    descends once, HYP_1 fails too, the gap stays open, and HYP_0
    holds the flip as a one-off (BOUNDED, 1 break). 14 confirmations
    for HYP_0. All bits rebuilt. A deeper node closes a gap 0 times.
P3. Every other specimen comes out as in v6.4 (long_period still not
    found under the sent cap).
P4. Because both levels rebuild the same bits, the child never closes
    a gap the parent leaves open, on any specimen.
P5. Something no prediction names.

================================================================
Added 20:30, before the v6.6 and v6.7 runs
================================================================
v6.6 = v6.5 + the observed-unknown correction Turtle sent, listed:
  change 12: ChannelKind ONE_OFF is replaced by OBSERVED_UNKNOWN.
             Channel gains observed_count (starts at 1).
  change 13: handle_break() as sent: structure found in the residual
             is recorded as an OBSERVED_UNKNOWN with count 1. No
             conclusion is drawn. The hypothesis is BOUNDED, kept.
  change 14: evaluate_channels() as sent, run after every frame: an
             observed unknown seen FLOOR (5) times is promoted.
Claude's fills, labeled (the sent code leaves these open):
  - count_occurrences: two deviations are "the same" when their
    mechanism is the same once position is taken out (for points:
    the offsets between the points). Counted over the recorded
    breaks, not by a new scan of the log.
  - the count is kept current below the floor too.
  - kind at promotion: DETERMINISTIC when the occurrences are evenly
    spaced, otherwise STOCHASTIC.
  - "no structure in the residual" keeps the existing path (the
    comparison test; an unexplained break stays on the bench).
  - the waiting register export also lists the observed unknowns
    that are not yet promoted.
  - Channel keeps its support and bound fields and gains signature.
  - specimens irregular_flips (6 flips, uneven spacing) and
    regular_flips (8 flips, one every 4,096 bits) are mine.

U1. single_flip: const 0, BOUNDED, 1 break; one channel of kind
    OBSERVED_UNKNOWN, count 1, never promoted; the waiting register
    exports it; all bits rebuilt.
U2. irregular_flips: 6 breaks, 6 channels with one signature;
    promoted to STOCHASTIC at the 5th; final count 6; all bits
    rebuilt; 0 observed unknowns left in the waiting register.
U3. regular_flips: 8 breaks, one signature; promoted to
    DETERMINISTIC at the 5th; final count 8; all bits rebuilt.
U4. Every other specimen comes out as in v6.5
    (two_descriptions_flip: its channel is an OBSERVED_UNKNOWN,
    count 1).

v6.7 = v6.6 + Turtle's clarification "it can take a part of
something else. like sphinx is lion body with head (human)":
  change 15: stored structures get one canonical form (a period is
             written from absolute position 0; the two sources of an
             xor are ordered by length and by a fixed polarity), so
             the same part has the same content address wherever it
             is found.
  change 16: operator "ref": a part of a structure may be a reference
             to another node or to a part of another node (with an
             invert flag, because a source inside an XOR is only
             known up to inversion).
  change 17: when a structure is stored, each part that is already a
             part of a standing node is replaced by a reference to it.
  change 18: more than one root: a root that does not rebuild a frame
             is not broken by it when another root does. If no root
             rebuilds the frame, the break goes to the root that
             confirmed last.
  change 19: an observed unknown promoted as DETERMINISTIC also tries
             to graduate into a structure of its own (the sent text:
             "or a new structural hypothesis"): detection runs on the
             first span where it was seen; if the result rebuilds
             every span of the occurrences, it becomes a new node.
All five are Claude's translations. Specimen sphinx is mine, from
Turtle's example: 8 frames of lion (source a XOR source b), 8 frames
of human (c XOR d), 8 frames of sphinx (a XOR d). Periods 61, 67, 71,
73 bits.

S1. sphinx: at the end three roots. HYP_0 lion xor(61, 67), HYP_1
    human xor(71, 73), and a third node made only of references:
    xor(ref to the 61-bit part of HYP_0, ref to the 73-bit part of
    HYP_1).
S2. The third node is not made at once. Frames 16-20 are first held
    as five observed unknowns on HYP_1 with one signature, each one
    xor(ref HYP_0 61-bit part, ref HYP_1 71-bit part). At the fifth
    they are promoted DETERMINISTIC and the new node is made. It
    then confirms on frames 21-23 (3 confirmations).
S3. All 24,576 bits rebuilt.
S4. Every other specimen comes out as in v6.6.
S5. Something no prediction names.

================================================================
Added 20:50, before the v6.8 run and before the picture run
================================================================
What the v6.8 run tries to learn: what the three sent pieces do.
What the picture run tries to learn: what the unchanged v6.8 engine
stores when the stream is a 1-bit picture, row by row. (Turtle's
question: can it do image composition, pasting bits into a frame
buffer, vector graphics, font and text placement.)

v6.8 = v6.7 + three pieces as sent, listed:
  change 20: evaluate_channels(): at FLOOR sightings the try to make
             a node runs at ANY spacing. Spacing only sets the kind.
  change 21: when no root rebuilds a frame, the break goes to EVERY
             root. handle_break() takes precomputed_residual.
  change 22: focus() with the doubling schedule: windows of 2, 4, 8
             frames, each starting at the oldest open unknown.
Claude's decisions inside it, labeled:
  - REPAIR: as sent, MAX_WIDEN_FRAMES is set inside "if open_ph:" and
    read after it. On a first frame with no structure there is no
    open unknown, and the read raises an error. The line is moved up,
    above the "if". Nothing else in focus() is changed.
  - As sent, "where" uses the frame start for every mechanism. (v6.7
    used the point's own position for a point.) So the kind is judged
    by frame spacing.
  - Kept from v6.6/v6.7, because the sent piece leaves them out and
    says nothing about them: the PROMOTED_TO_CHANNEL record, and the
    count upkeep on channels that are already promoted.
  - Kept: navigate() runs before handle_break() for each root (the
    v6.5 rule: descend first).
  - get_best_description_length() stays in the file. Nothing calls it.
  - Specimens sphinx_uneven, lion_human_horse, late_long_period.
Machine time, stated before the run: one detection on a window with
no structure takes 0.1 s at 1 frame, 0.4 s at 2, 1.6 s at 4, so about
6.5 s at 8. I set no limit. random_noise will take minutes, not 3 s.

V1. long_period: FOUND at frame 2, by the 4-frame step (the window
    is 3 frames, 3,072 bits, because the stream is only that long).
    Period, 1,500-bit motif. 2 unknowns minted, both resolved. 13
    confirmations. All 16,384 bits rebuilt. The 2-frame window does
    not find it: 2,048 bits cannot show a 1,500-bit motif two times.
    Wide windows tested: (0,2048) four times, (0,3072) one time.
V2. random_noise: nothing accepted, 32 open unknowns, 0 bits rebuilt.
    About 4 minutes. Wide windows tested: (0,2048) 33 times, (0,4096)
    30 times, (0,8192) 25 times. Frames 8-31 are never inside a wide
    window: every window starts at bit 0 and stops at bit 8,192.
V3. sphinx: both readings are recorded. 10 observed unknowns, two
    signatures: 5 on the lion (its 67-bit part with the human's
    73-bit part), 5 on the human (lion 61 with human 71). At frame 20
    both are promoted DETERMINISTIC. TWO nodes are made, not one:
    HYP_2 and HYP_3, with the same written form
    xor(ref HYP_0 part 0, ref HYP_1 part 1). Each try to make a node
    is keyed by signature, and there are two signatures for one
    thing. Both confirm 3 times. All 24,576 bits rebuilt.
V4. sphinx_uneven (sphinx frames at 16, 17, 19, 22, 26, 31, human
    frames between): promoted STOCHASTIC at frame 26. The node is
    made at frame 26 (two copies, as in V3). It confirms 1 time, at
    frame 31. All 32,768 bits rebuilt.
    ARM: the v6.7 file on the same bits makes no third node. It ends
    with 6 observed sightings on the human, promoted STOCHASTIC.
V5. lion_human_horse (the third thing shares no part): at the first
    horse frame no root's residual has structure. The comparison
    test runs one time per root. Two horse nodes with the same
    written form are made (HYP_2, HYP_3), each with a BOUNDARY
    record. 7 confirmations each. All 24,576 bits rebuilt.
V6. late_long_period (8 frames of noise, then the 1,500-bit motif for
    8 frames): NOT found. 16 open unknowns, 0 bits rebuilt. The
    window starts at the oldest open unknown (bit 0) and stops 8
    frames after it. The period starts at frame 8.
V7. Every other specimen comes out as in v6.7.
V8. Something no prediction names.

PICTURE RUN. Engine file v6.8, unchanged. The sensor writes the
picture row by row, one bit per pixel, nothing else. All pictures
are 64 pixels wide and 256 rows (16 frames; one frame = 16 rows).
The pictures and the sensor are Claude's.

P1. stripes_vertical (4 pixels on, 4 off): one node, period, motif
    11110000, 15 confirmations, all bits rebuilt. About 80 characters
    for 16,384 pixels.
P2. checkerboard (squares of 8 x 8 pixels): NOT stored as an XOR of
    two periods. Frame 0: nothing found, one unknown minted. Frame 1:
    the 2-frame window finds one plain period with a 1,024-bit motif
    (one whole band of 16 rows written out). The unknown is resolved.
    14 confirmations. All bits rebuilt. About 1,100 characters.
P3. line_twice (one slanted line, drawn a second time 128 rows
    lower): node 1 = period 129 (two ones in the motif), 7
    confirmations. Frames 8-12: five observed unknowns, one
    signature, promoted DETERMINISTIC, and a second node is made:
    the same motif turned by 65 places. 3 confirmations. All bits
    rebuilt. The second node holds its own full motif. No reference
    joins the two nodes.
P4. stamps (one 8 x 8 stamp pasted at 7 places, one per frame, and
    one frame with two stamps; empty background): node = const 0.
    The 7 single stamps are 7 observed sightings with ONE signature,
    promoted STOCHASTIC at the 5th. No node is made for the stamp:
    the try at frame 9 fails, because a list of points holds fixed
    positions. The frame with two stamps is a different unknown,
    count 1, and stays in the register. All bits rebuilt. Each stamp
    is written out in full each time.
P5. text_same_line (the letters THEHOTEL in a 5 x 7 font, the same
    line 32 times): one node, period with a 512-bit motif (one whole
    text line, 8 rows of 64 pixels). 15 confirmations. All bits
    rebuilt. No node for a letter.
P6. text_page (32 lines of 8 letters, picked from T E L I O H by a
    seeded random pick): nothing found. 16 open unknowns. 0 bits
    rebuilt. About 2 minutes.
P7. Something no prediction names.

================================================================
Added 21:15, before the v6.9 runs
================================================================
What the v6.9 runs try to learn: what the five sent pieces do, on
the 16 specimens and on the same six pictures.

v6.9 = v6.8 + five pieces as sent, listed:
  change 23: RefOp takes "offset" (as sent: the generated bits are
             turned inside the span). The finder is sent as prose
             only; my code for it: in handle_break(), when detection
             on the residual fails, each standing node and each of
             its parts is generated over the span and compared with
             the residual at every turn. A match is recorded as an
             observed unknown, ref(node, part, offset).
  change 24: new_hypothesis(): a structure with the same written
             form as a standing node is that node. Evidence is added.
  change 25: focus(): the wide window ends at the current frame and
             reaches back 2, 4, 8 frames (so 3, 5, 9 frames long).
  change 26: a node made by focus() from fewer than FLOOR frames is
             provisional (IN_COMPARISON).
  change 27: PeriodOp takes a motif that is a structure.
Claude's decisions inside it, labeled:
  - change 24, REPAIR: the sent line is canonical(link_parts(s)).
    link_parts looks each part up in an index that holds the written
    form from position 0. Called first, it finds nothing, and a new
    node holds no reference. The v6.7 order is kept. The check reads
    both forms of the new structure: parts written out, and parts as
    references. An ARM runs the two lines exactly as sent.
  - change 26, FILL: the sent note gives two wordings and no code.
    Mine: a provisional node is still put to every frame and gains
    evidence when it rebuilds one. It takes no break. When no
    standing node exists and no node rebuilds the frame, focus()
    runs. A provisional node becomes ACTIVE at FLOOR frames of
    evidence (record REACHED_FLOOR). As sent, the test is "fewer
    than FLOOR frames" (the sent comment says "1 frame").
  - change 27, REPAIR: as sent the motif length is taken from
    description_length(motif), a count of characters. A stored
    "length" is used (the sent comment names it). serialize(),
    canonical(), part_index() and short() are made to read such a
    motif. The sent text has nothing that MAKES such a motif.
  - change 23: the signature of a ref leaves the offset out.

W1. Dedup. sphinx and sphinx_uneven: ONE third node, written as
    references, with 2 GRADUATED records on it. Both readings stay
    recorded (10 observed unknowns). lion_human_horse: ONE horse
    node. ARM (the two calls in the sent order): the sphinx's third
    node holds both motifs in full, about 317 characters, and no
    reference. The horse is one node there too.
W2. Backward window. long_period: found at frame 2, windows
    (0,2048) x3 and (0,3072) x1. late_long_period: FOUND at frame
    10, by the window (8192, 3072). The 8 noise frames stay open
    unknowns. 8,192 of 16,384 bits rebuilt. random_noise: nothing
    accepted, 32 open unknowns, and SLOWER than v6.8: about 320 s
    (v6.8: 240 s). The longest window is 9 frames, not 8.
W3. Provisional nodes. constant, periodic, interleaved,
    xor_composed, single_flip, true_xor_composed, two_descriptions
    and two_descriptions_flip end as in v6.8.
    irregular_flips and regular_flips CHANGE. The first flip comes
    while const 0 is still provisional. So it goes to focus() and
    becomes a node of its own, "point at [p]". That node also
    rebuilds every all-zero frame, reaches FLOOR on them, and
    stands. Each later flip then breaks two roots and is counted two
    times. regular_flips: kind STOCHASTIC (v6.8: DETERMINISTIC),
    final count 13. irregular_flips: final count 9. All bits rebuilt.
W4. Change 23: the finder makes 0 references with an offset, on
    every specimen and every picture.
W5. Change 27: no period with a structure as its motif is made
    anywhere.
W6. Something no prediction names.

Pictures on v6.9:
Q1. stripes_vertical, checkerboard, line_twice, text_same_line: the
    same nodes as on v6.8. The checkerboard is again one plain
    period with a 1,024-bit motif. line_twice is again two separate
    nodes.
Q2. stamps: WORSE, not better. The first four stamps come while
    const 0 is provisional. Each one becomes a node of its own (a
    list of points), and each such node reaches FLOOR on the empty
    frames. Later stamps break every standing root. Result: 6 nodes
    (the sixth is the two-stamp frame, made because 5 roots each
    count it one time), 12 channels, about 4,500 characters (v6.8:
    1,853). No reference with a place. All bits rebuilt.
Q3. text_page: no letter is found. A node that is made is a
    listing: the first text line of its window as a period, and a
    list of every changed bit, under 10 percent smaller than the
    bits. I do not predict how many.
Q4. Something no prediction names.

================================================================
Added 21:30, before the v6.10 runs (written before any v6.9 output
was read)
================================================================
What the v6.10 runs try to learn: does a loop that compares the
patterns the engine holds, one with another, find a part and its
places without help, and find a smaller pattern inside a larger one?

v6.10 = v6.9 + Claude's translation of Turtle (12-09): "the system
should have been able to find this fault for itself too" and "that
can only be found by identifying the local patterns, then comparing
the local patterns to each other. you build a tree structure, then
compare these trees to other trees to see if they make a subset
within a larger tree." Listed:
  change 28: the secondary loop, compare_held_patterns(), after every
             frame. Every list of points the engine holds (a node, a
             part, an observed unknown) is a local pattern. Its shape
             is the list with the place taken out (written from
             position 0).
             MINT: one shape held at FLOOR or more places is minted
             as a part (the mint law). A part has no place of its
             own and is not put to frames (new status PART).
             COMPARE: each part is put to each held pattern at every
             lag. Where all of the part's points are in the pattern,
             the pattern holds that part at that place. The fact is
             recorded (HOLDS_PART). A part can hold a part.
             REWRITE: the pattern is rewritten as references to its
             parts at their places only when that writing is shorter
             and gives the same bits.
  change 29: the same comparison for two period nodes: if one motif
             is the other turned, the later node is the earlier one
             moved (record SAME_AS_MOVED; rewritten when shorter).
  change 30: the offset of a reference becomes a move along the
             stream. (As sent in v6.9 it turned the bits inside one
             span.) find_moved_part() is changed to match.
All three are Claude's. The engine does not invent the reference
with a place. I give it that operator. What it now does by itself
is find the repeat and build the tree.
Not built: order inside one pattern (the 8 marks of one bar, 32
apart). The picture "bars" is Turtle's example: a bar of 8 lines,
and a figure of 8 lines on, 2 off, 8 on. It is 32 pixels wide so
that the 18-line figure fits inside one frame (32 lines).

X1. The 16 specimens: same nodes, status and counts as v6.9. In
    irregular_flips and regular_flips a part of ONE point is minted
    (the single mark, held at 5 places). Each flip is recorded as
    that part at a place. Nothing is rewritten there: a reference
    is longer than a list of one point.
X2. stamps: one part is minted at frame 9 (the 5th place). Every
    single stamp the engine holds (4 nodes, 7 channels) is rewritten
    as that part at a place. The two-stamp frame (5 channels, 1
    node) is rewritten as the part at two places. The stamp's shape
    is written one time. About 2,400 characters. All bits rebuilt.
X3. line_twice: the second node is rewritten as the first node moved
    by 65 bits. About 85 characters where it was 198.
X4. bars: part I is minted at frame 6 (the 5th bar). The 6 bar nodes
    are rewritten as I at a place. Frames 9-12: each figure is
    recorded as holding I at two places, and is not rewritten (two
    references are longer than its list of 16 points). Frame 13:
    part II is minted (the 5th figure). The figure nodes are
    rewritten as II at a place. Part II is recorded as holding part
    I at 0 and at 320 (10 lines lower). The 8 marks inside I are not
    found as an order. No node reaches FLOOR: all 13 stay
    provisional. All bits rebuilt.
X5. stripes_vertical, checkerboard, text_same_line, text_page: as on
    v6.9.
X6. The finder of change 23 makes 0 references.
X7. Something no prediction names.

================================================================
Added 21:40, before the speed check (v6.10f)
================================================================
What this check tries to learn: is the record of a faster copy of
v6.10 equal to the record of v6.10 on every specimen and picture,
and how long does it take.
v6.10f = v6.10 with two subroutines rewritten for speed (Claude's):
  - smallest_exact_lag(): an exact lag L puts the first 32 elements
    again at position L. Only those places are tested, in rising
    order. The full test on each place is unchanged.
  - difference_at_a_lag(): the layer at lag L is made by one XOR of
    the two runs taken as whole numbers, not element by element.
Nothing else is changed. No rule, no order, no constant.
F1. The record is equal on all 16 specimens and all 7 pictures
    (every field but the seconds).
F2. random_noise takes under 15 s (v6.10: 328 s).

================================================================
Added 21:55, before the device-choice check (v6.10g)
================================================================
Turtle (12-09): "we could set it to have gpu time tables and just
choose gpu or cpu depending on which job is faster."
What this check tries to learn: with one job written in more than
one version, and a measured time table to choose by, is the record
still equal, and which version does the table choose.
v6.10g = v6.10f + a device choice for ONE job (Claude's build):
  - the job: the lags of every layer of one window (the inner step
    of difference_at_a_lag, where the run time is).
  - version "cpu": the present subroutine.
  - version "cpu_array": the same job as array arithmetic (numpy).
    It marks the lags that can be exact by a sum test, then gives
    each marked lag the unchanged full test.
  - version "gpu": the same array code through cupy.
  - time_table.py measures every version this machine has, on
    windows of 1 to 16 frames, checks that all versions give the
    same answer, and writes time_table.json. The engine reads the
    table and takes the faster version for each window length.
No rule, order or constant of the engine is changed.
G1. The record is equal to v6.10 on all 23, with the cpu version
    forced, with the cpu_array version forced, and with the table.
G2. In my shell on yggdrasil the plain cpu version is faster than
    the array version at every window length. So the table chooses
    cpu everywhere there, and the run time does not change.
G3. The gpu column is empty in my shell: it has no GPU device. The
    gpu version is NOT run by me. It is unproven until a run is
    started in Windows.
Added 21:58, same check. Turtle (12-09): "it can even lock the
hardware specks and have a lookup. if it detects something has
changed or is on a different machine with different hardware
reference or retest."
  - The time table is kept per hardware signature (processor,
    number of processors, memory, GPU, Python and library versions).
    time_table.json holds one table for each signature it has seen.
  - At the start of a run the runner reads the signature. Table
    found: it is used. Not found (a change, or another machine): the
    versions are measured again and the new table is added.
G4. My shell on yggdrasil and the cloud computer get two different
    signatures and two tables. A second start on the same machine
    finds its table and measures nothing.

================================================================
Added 22:12, before the v6.11 run and its ARM
================================================================
What the run tries to learn: what the three sent pieces do.
v6.11 = v6.10 (the fast copy, v6.10g) + three pieces AS SENT:
  change 31: find_internal_stride(), and the rewrite of a part with
             one stride as period(motif = one point, length = the
             whole span of the part).
  change 32: count_occurrences() counts one event one time (unique
             signature and frame), not one time per channel.
  change 33: navigate(): a node gets a confirmation and a frame of
             evidence only when it wrote at least one 1 in the frame.
ARM, v6.11x = v6.10g + change 32 as sent + two changes of Claude's
in place of 31 and 33:
  31x: the period gets a stop ("cycles"). A part with one stride is
       written as "one point, every k bits, n times". The stride is
       recorded always. The rewrite is taken only when it is shorter
       and gives the same bits (the standing rule of the loop).
  33x: a frame is evidence for a node when it lies inside the node's
       extent. A const and a period have no ends. A list of points
       ends at its last point.
One new picture, Claude's: tall_bars (bars of 24 lines, 6 places).

About change 33 as sent: it is my own offer 3, word for word. I did
not think it through. A const 0 node writes no 1 in any frame.

M1. constant: the const 0 node never gets a confirmation. It ends
    provisional, 0 confirmations. All bits rebuilt.
M2. Because const 0 never stands, a break on a zero background does
    not become an observed unknown. It goes to focus() and becomes a
    provisional node. single_flip: 2 provisional nodes, empty
    register. irregular_flips and regular_flips: one node for each
    flip (6 and 8), no channel, no STOCHASTIC or DETERMINISTIC. The
    one-point part is still minted at the 5th place.
M3. stamps: no channel. 7 stamp nodes and 1 two-stamp node, all
    provisional. The part is minted at frame 9. All are written as
    references. About 1,050 characters. All bits rebuilt.
M4. bars: the stride 32 is found in part I, but the sent writing is
    137 characters and the list is 86. Not taken. As v6.10.
M5. tall_bars: the part is minted at the 5th bar. The sent writing
    is taken (137 characters, the list is 164). It writes 1 mark
    where the part has 24: one mark every 737 bits. The bar nodes
    are then NOT written as references, because a reference no
    longer gives the same bits. All bits are still rebuilt, from the
    nodes' own lists.
M6. Change 32 has no effect that can be seen: no event stands on two
    roots with one signature.
M7. Every specimen and picture with no zero background comes out as
    v6.10.
M8. Something no prediction names.

A1. constant: const 0 stands, 31 confirmations, as v6.10.
A2. The node made from a first flip stays provisional with 0
    confirmations. irregular_flips: 5 sightings, STOCHASTIC.
    regular_flips: 7 sightings, DETERMINISTIC. single_flip: 1
    observed unknown, as v6.10.
A3. stamps: const 0 stands. 4 provisional stamp nodes (the first
    four). 4 channels: 3 single stamps (count 3, not promoted) and
    the two-stamp frame (count 1). 4 observed unknowns in the
    register. The part is minted at frame 9. About 1,050 characters.
A4. bars: "stride 32, 8 marks" is recorded for part I. It is not
    rewritten: the writing with a stop is longer than 8 points.
A5. tall_bars: "stride 32, 24 marks" is recorded. The part is
    rewritten as one point, every 32 bits, 24 times, with the same
    bits. The bar nodes are references. All bits rebuilt.
A6. Everything else as v6.10.
A7. Something no prediction names.

================================================================
Added 22:28, before the v6.12 run and its ARM
================================================================
What the run tries to learn: what the one sent change does.
v6.12 = v6.11x + ONE change as sent:
  change 34: in the main loop "elif standing:" becomes "elif roots:".
             When no root rebuilds a frame, every root takes the
             break, a provisional root too. focus() runs only when
             no root exists at all.
ARM, v6.12x = v6.11x + Claude's form of the same change:
  34x: a provisional root takes the break only when its residual has
       structure (the break is then an observed unknown). When its
       residual has no structure it takes nothing and stays
       provisional, and focus() runs on the frame.
Read from the code before the run: handle_break() sets a node to
BOUNDED. So as sent a provisional node stands at its first break,
and after the first node exists focus() never runs again.

N1. stamps: no stamp node. All 8 stamp frames are sightings on
    const 0. The 7 single stamps have one signature: count 7,
    promoted STOCHASTIC at the 5th (frame 9). The two-stamp frame:
    count 1, in the register. The part is minted at frame 9. About
    1,055 characters. All bits rebuilt.
N2. No flip node. irregular_flips: 6 sightings, STOCHASTIC.
    regular_flips: 8 sightings, DETERMINISTIC.
N3. bars: const 0 is the only node. 12 channels: 6 bars (count 6)
    and 6 figures (count 6), both DETERMINISTIC. Parts I and II are
    minted at frames 6 and 13. II holds I at 0 and at 320. "Stride
    32, 8 marks" is recorded. About 1,330 characters.
N4. tall_bars: 6 channels, count 6, DETERMINISTIC. The part is
    written with a stop (149 characters). About 730 characters.
N5. text_page goes BACK to the lock-in. The frame-0 listing node
    takes the break at frame 1 and stands. focus() does not run
    again: no unknown is minted, no wide window is tested. 2 of 16
    frames rebuilt (0 and 8), 1 observed unknown, 14 breaks on the
    bench.
N6. The other 18 records are equal to v6.11x.
N7. Something no prediction names.

P1. v6.12x: stamps, both flip specimens, bars, tall_bars come out
    as in v6.12.
P2. v6.12x, text_page: focus() runs on frames 1-7 (7 open unknowns,
    wide windows tested). At frame 8 the residual passes as a list
    of points (1,017 characters for 1,024 bits). The listing node
    takes it and stands. Frames 9-15 are breaks on the bench. 2 of
    16 frames rebuilt.
P3. The other 18 records are equal to v6.11x.
P4. Something no prediction names.

================================================================
Note added 22:55, after Turtle's ruling on text_page
================================================================
Several predictions above (Q3, N5, P2) call the frame-0 node of
text_page a "listing". That word carried a wrong reading of mine.
Turtle: "1,012 < 1,024. this is exactly what i want. so the report
is wrong. that is decompositional structures. having the same gene
show up twice in dna is rare and small but extremely significant
and we cant dismiss that."
The node is a decomposition: text line 2 is text line 1 with 67 of
its 512 bits changed. The predictions are left as they were written.
The predicted numbers were right.

================================================================
v6.13 -- written 2026-12-09 23:25, before the build is run
================================================================
What the run tries to learn: what the engine expects of the next
frame from what it holds, and how far that is from the frame that
comes.

v6.13 = v6.12x + change 35 (deduce, and the overlay comparison).
Turtle: "deduce is just the frame decomposition rebuild but
timestep +1 instead of now." "you basically just do an overlay and
do a bit comparison there."
Each root node writes the frame it expects next (the node, and a
DETERMINISTIC sighting when one is due). When the frame comes it is
laid over the expected frame and the bits are compared. One DEDUCED
line per root per frame. Nothing else is changed.
Machine limits: none set. 16 specimens and 8 pictures, once, on
yggdrasil.

D1. Nothing else changes. With the DEDUCED lines and the two new
    counters taken out, 24 of 24 records are equal to v6.12x.
D2. random_noise: no node, so no expected frame. 0 DEDUCED lines.
D3. One node, and every later frame comes as expected:
    constant 31 of 31, periodic 15 of 15, interleaved 15,
    xor_composed 7, stripes_vertical 15, text_same_line 15,
    true_xor_composed 15, two_descriptions 15, checkerboard 14,
    long_period 13, late_long_period 5.
D4. single_flip: 31 expected frames, 30 exact. Frame 16: 1 bit
    present but not expected.
    irregular_flips: 31, 25 exact. 6 frames with 1 bit present but
    not expected. No sighting is ever due (STOCHASTIC).
    regular_flips: 31, 26 exact. Flips 1 to 5 (frames 2, 6, 10, 14,
    18): 1 bit present but not expected. Flips 6, 7, 8 (frames 22,
    26, 30): the sighting is due and the frame comes exactly as
    expected.
D5. stamps: 15, 7 exact. 7 frames with 24 bits present but not
    expected, frame 14 with 48. No sighting is ever due.
D6. bars: the engine knows WHEN, not WHERE. 15 expected frames,
    1 exact (frame 1). Frames 2-6: 8 bits not expected. A bar is
    due in frame 7 and is written at the place of the bar of
    frame 6: 8 expected but absent, 8 present but not expected.
    A bar is due in frame 8 and none comes: 8 absent. Frames 9-13:
    16 not expected. Frame 14: 16 absent, 16 not expected.
    Frame 15: 16 absent.
    tall_bars: 15, 8 exact. Frames 2-6: 24 not expected. Frame 7:
    24 absent, 24 not expected. Frame 8: 24 absent.
D7. text_page: one node. 15 expected frames; each is text line 1
    two times. None exact. Bits that differ, frames 1 to 15:
    211, 218, 251, 213, 218, 204, 217, 161, 237, 186, 195, 167,
    188, 176, 196.
D8. Several nodes: each root writes its own expected frame.
    sphinx: HYP_0 exact in 8 of 23 (frames 1-7, and frame 21 where
    its sighting is due and is continued). HYP_1 8 of 15 (frames
    9-15 and 21). HYP_2 3 of 3. A root that misses, misses by
    about half the bits (400 to 620 of 1,024).
    lion_human_horse: HYP_0 7 of 23, HYP_1 7 of 15, HYP_2 7 of 7.
    sphinx_uneven: HYP_0 7 of 31, HYP_1 17 of 23, HYP_2 1 of 5.
    No sighting is ever due (STOCHASTIC).
    line_twice: HYP_0 8 of 15 (frames 1-7, and frame 13 where its
    sighting is due). HYP_1 3 of 3.
    two_descriptions_flip: 14 of 15. Frame 8: 1 bit differs.
D9. Something no prediction names.

================================================================
v6.13c, v6.14, v6.14x -- written 2026-12-09 23:50, before any of
the three is built or run
================================================================
What the runs try to learn: what the two sent changes do, each one
alone.

v6.13c = v6.13 + change 36 as sent: one count per signature
         (a set of frame starts per signature). Speed only.
v6.14  = v6.13c + change 37 as sent: the overlay feeds the engine.
         An exact frame is logged PREDICTION_CONFIRMED. On a miss
         the XOR of the expected frame and the frame that came goes
         to handle_break(). The rest of the main loop is unchanged.
v6.14x = v6.13c + change 37x, the form of Claude: a root whose
         expected frame held a due sighting, and came exactly,
         records that sighting also when another root rebuilds the
         frame. Nothing is done on a miss beyond the DEDUCED line.
Machine limits: none set. Each runs once on yggdrasil, 16 specimens
and 8 pictures.

v6.13c
C1. 24 of 24 records are equal to v6.13.

v6.14, as sent
S1. With the DEDUCED and PREDICTION_CONFIRMED lines and the two
    counters taken out, 12 of 24 records are equal to v6.13c: the
    11 one-node specimens (constant, periodic, interleaved,
    xor_composed, stripes_vertical, text_same_line,
    true_xor_composed, two_descriptions, checkerboard, long_period,
    late_long_period) and random_noise.
S2. When no root rebuilds a frame, every miss is handled twice:
    once by the new overlay step, once by the unchanged break step.
    Each sighting gets two channels with one signature in one frame.
S3. No channel is DETERMINISTIC anywhere. The list of places holds
    each place twice, so the steps are not even. No sighting is ever
    due. regular_flips: flips 6, 7, 8 are not expected (23 of 31
    exact; v6.13: 26).
S4. Two equal channels in one frame cancel in rebuild(). Frames
    rebuilt: single_flip 31 of 32, irregular_flips 26 of 32,
    regular_flips 24 of 32, two_descriptions_flip 15 of 16,
    stamps 8 of 16, bars 4 of 16, tall_bars 10 of 16, text_page
    1 of 16. sphinx, sphinx_uneven, lion_human_horse, line_twice
    stay full.
S5. A root takes a break in every frame it misses, also when
    another root rebuilds the frame. lion_human_horse: lion node
    18 breaks (v6.13: 2), human node 9 (v6.13: 1).
S6. text_page goes back to the v6.12 form. The overlay step gives
    the frame-0 node the break at frame 1 and it stands. focus()
    does not run again: 0 unknowns minted. 30 breaks on the node,
    28 entries on the bench.
S7. sphinx: 26 channels (v6.13: 10), none DETERMINISTIC. The sphinx
    node is still made at frame 20.
S8. Something no prediction names.

v6.14x
X1. 22 of 24 records are equal to v6.13c. Only sphinx and
    line_twice differ.
X2. sphinx: the lion node and the human node keep their sighting
    at frames 21, 22, 23. Exact frames: lion node 10 of 23 (v6.13:
    8), human node 10 of 15 (v6.13: 8), sphinx node 3 of 3.
    16 channels, all DETERMINISTIC. 24 of 24 frames rebuilt.
X3. line_twice: the first node keeps its sighting at frames 13, 14,
    15. Exact: 10 of 15 (v6.13: 8). 8 channels (v6.13: 5).
X4. Something no prediction names.

Time measure (machine, a made-up stream that is in no specimen
set: zeros, one flipped bit in every frame, places from a fixed
random list; 150, 300 and 600 frames; v6.13 and v6.13c)
T1. v6.13: when the frames double, the time grows about 8 times.
T2. v6.13c is faster, but not flat: when the frames double, its
    time grows about 4 times. evaluate_channels(), the secondary
    loop and deduce() still walk every channel in every frame.

================================================================
v6.15 (as sent), its steps, and v6.15x (ARM) -- written 2026-12-10
09:25, before any of them is built or run
================================================================
What the runs try to learn: what each sent change does alone, and
whether Turtle's proposal (direct lookups, serial and sample
reprocessing in place of all permutations) makes the time per
frame flat.

As sent, all on the base v6.14x:
  step O      the overlay as sent (PREDICTION_CONFIRMED, DUE_NOT_MET,
              no call to handle_break(), the sent main loop)
  step O+M1   + the serial window (the last 10 parts)
  step O+M2   + find_moved_part_sampled (15 nodes at random)
  step O+M3   + evaluate_channels on the new channels only
  v6.15       O + M1 + M2 + M3
The ARM, my form:
  step XA     v6.14x + the DUE_NOT_MET line. The DEDUCED lines and
              rule 37x stay.
  step XB     XA + direct lookups (signature, shape, due sighting,
              lineage). Meant to give the same record.
  v6.15x      XB + serial and sample: the secondary loop takes what
              is new, the holders of a part minted now, and 15 held
              patterns at random; the parts tried are the last 10 and
              15 others at random; find_moved_part the same way. The
              engine has its own random generator with a fixed start,
              so a run can be repeated.
Machine limits: none set. Each runs once on yggdrasil, 16 specimens
and 8 pictures. In the comparisons below the DEDUCED,
PREDICTION_CONFIRMED and DUE_NOT_MET lines and the two counters are
taken out where the two sides do not both write them.

Step O, against v6.14x
O1. 21 of 24 records equal. Not equal: regular_flips, sphinx,
    line_twice.
O2. The sent code does not record a sighting. It adds 1 to the
    confirmations of the node and puts the frame in the evidence of
    the node. regular_flips: const 0 has 26 confirmations (v6.14x:
    23); frames 22, 26 and 30, each with a flip, are evidence of
    const 0.
O3. sphinx goes back to the v6.13 form: 10 channels (v6.14x: 16).
    The lion node and the human node are exact in 8 frames (v6.14x:
    10), and each has 8 confirmations (v6.14x: 7). line_twice:
    5 channels (8); the first node exact in 8 (10), 8
    confirmations (7).
O4. DUE_NOT_MET lines: bars 4 (frames 7, 8, 14, 15), tall_bars 2
    (frames 7, 8), none in any other record.

Step O+M1, against step O
M1a. 19 of 24 equal. Not equal: the 5 records with a part
     (irregular_flips, regular_flips, stamps, bars, tall_bars).
M1b. A part is used one frame after it is minted: the HOLDS_PART
     and REWRITTEN lines of the patterns that made it come one
     frame later.
M1c. bars: the window is in the order minted, not larger first. A
     figure is matched as two bars. The 6 figure channels stay
     lists of 16 points. None is a reference to part II. Stored
     characters rise from 1,326 to about 1,750.

Step O+M2, against step O
M2a. 24 of 24 equal. No store in the set holds more than 3 nodes,
     so the sample of 15 takes all of them. The set cannot show
     what the sample loses.
M2b. By the code: the sent sample size is taken from the count of
     all nodes, and the list holds only the standing nodes. With a
     part or a provisional node in the store, a break with no
     structure raises an error. It gets a repair. A made-up stream
     checks the error before the repair.

Step O+M3, against step O
M3a. 16 of 24 equal. Not equal: the 8 records where a signature
     reaches 5 sightings (irregular_flips, regular_flips, stamps,
     bars, tall_bars, line_twice, sphinx, sphinx_uneven).
M3b. The first 4 channels of such a signature stay
     OBSERVED_UNKNOWN with counts 1, 2, 3, 4. The later ones keep
     the count of the frame they came in. regular_flips: 4
     OBSERVED_UNKNOWN and 4 DETERMINISTIC with counts 5, 6, 7, 8
     (v6.14x: 8 DETERMINISTIC, count 8). The waiting register
     gains those 4 channels.
M3c. The expected frames are the same as in step O.

v6.15 as sent, against v6.14x
V1. 16 of 24 equal. Not equal: irregular_flips, regular_flips,
    stamps, bars, tall_bars, line_twice, sphinx, sphinx_uneven.
V2. No frame has two equal channels. Frames rebuilt are the same
    as v6.14x in all 24.

The ARM
XA1. Step XA against v6.14x: 24 of 24 equal with the DUE_NOT_MET
     lines taken out. DUE_NOT_MET: bars 4, tall_bars 2.
XB1. Step XB against step XA: 24 of 24 equal, every field.
XC1. v6.15x against step XB: 24 of 24 equal, every field. No store
     in the set is larger than the window and the sample.

Time measure (machine; the made-up stream of the v6.14 record:
zeros, one flipped bit in every frame; 150, 300, 600, 1,200 frames)
T1. v6.15 as sent is not flat. Its time per frame grows with the
    frames about as v6.14x does (within 30% at 1,200 frames). The
    walk over every held pattern stays in the secondary loop, and
    one line of evaluate_channels still walks every channel.
T2. v6.15x: the time per frame at 1,200 frames is at most 1.5
    times the time per frame at 150.
T3. On that stream, at 600 frames, step XB and v6.15x end with the
    same store as step XA.

A second made-up stream, "late part" (in no specimen set): 2 empty
frames, 40 frames with two stamps each at 40 different spacings,
5 frames with one stamp, 10 empty frames. The part (one stamp) is
minted at frame 46, after the 40 patterns that hold it two times.
L1. Step XB (the full walk): all 40 old patterns are rewritten as
    references in frame 46.
L2. v6.15x: 10 to 15 of them in frame 46, all 40 by frame 49.

================================================================
v6.16 (as sent) and v6.16x (ARM) -- written 2026-12-10 13:20,
before either is built or run
================================================================
What the runs try to learn: what the three sent pieces do, and
what "unobserved means still pending" changes when it is built.

Turtle: "unobserved means still pending. not failed. its a
different condition. you predict something, and the result is
different than expected, and it does not translate or limit the
prediction, it just means that it was diverged from the prediction."

v6.16 = v6.15x + the three pieces as sent:
  A. the sent overlay: PREDICTION_CONFIRMED; with a sighting due on
     a root that did not rebuild the frame, the node gets 1
     confirmation and the frame as evidence; a divergence with a
     sighting due is logged UNOBSERVED on the channel. Nothing else.
  B. in focus(), the list of open unknowns is cut to the last 10.
  C. the specimen complex_mosaic.
v6.16x = v6.15x + my form:
  A'. the overlay of v6.15x; the line is named UNOBSERVED and holds
      the two counts, as sent.
  P.  pending: a DETERMINISTIC sighting stays due at every step
      after its last sighting, not only at the first. A sighting
      that comes a whole number of steps later keeps the channel
      on its step.
  B'. focus() reads a count of the open unknowns. No list.
  C'. complex_mosaic as sent, and a specimen of mine, many_parts.
Steps: v6.15x + B alone, v6.15x + B' alone, and v6.16x with the
full walk in the secondary loop (for many_parts).
Machine limits: none set. Each runs once on yggdrasil.

The 24 records of before (the DEDUCED, PREDICTION_CONFIRMED,
DUE_NOT_MET and UNOBSERVED lines and the two counters taken out
where the two sides do not both write them):
A1. v6.16 against v6.15x: 21 of 24 equal. Not equal:
    regular_flips, sphinx, line_twice. The sent overlay adds
    confirmations to nodes: const 0 has 26 (v6.15x: 23) with
    frames 22, 26, 30 as evidence; the lion node and the human
    node have 10 (7) with frames 21, 22, 23; the first node of
    line_twice has 10 (7) with frames 13, 14, 15.
A2. v6.16: 6 UNOBSERVED lines, at the places of the 6 DUE_NOT_MET
    lines of v6.15x (bars 7, 8, 14, 15; tall_bars 7, 8).
A3. Step B alone against v6.15x: 24 of 24 equal, every field. The
    list is only read as "is there one?". Cutting it changes
    nothing, and the list is still built from every unknown.
X1. v6.16x against v6.15x: 22 of 24 equal. Not equal: bars and
    tall_bars. The last bar stays due in every later frame.
X2. v6.16x UNOBSERVED lines: bars 11 (frame 7; frames 8 to 15 for
    the bar; frames 14 and 15 for the figure). tall_bars 9 (frame
    7; frames 8 to 15). Expected frames that come exactly:
    tall_bars 1 of 15 (v6.15x: 8). bars 1 of 15 (the same).
X3. Step B' alone against v6.15x: 24 of 24 equal, every field.

complex_mosaic, as sent (my reading: every frame holds all 15
patterns at 15 fixed places, the order shuffled in every frame):
C1. v6.16 and v6.16x: 0 parts. 99 observed unknowns with 99
    different signatures, each seen once. No DETERMINISTIC channel.
    100 of 100 frames rebuilt. 99 expected frames, none exact.
C2. So it does not test the window or the sample. A part is minted
    only from a whole held pattern that comes at 5 places. No
    whole frame comes two times.

many_parts (mine: 40 patterns; 200 frames with one pattern each,
every pattern 5 times; then 40 frames with two patterns each):
P1. The full-walk step: 40 parts. Each of the 40 two-pattern
    frames is recorded with both of its parts in the frame it
    comes.
P2. v6.16x: 40 parts. In the frame they come, 12 to 20 of the 40
    two-pattern frames are recorded with both parts. At the end of
    the stream, 33 to 40.
P3. v6.16 gives the numbers of v6.16x (the same secondary loop,
    the same start of the generator).

Skipped step (a made-up stream, in no specimen set: flips at one
place in frames 2, 6, 10, 14, 18, 22; none in 26; then 30, 34, 38,
42; 48 frames):
K1. v6.16: frame 26 is UNOBSERVED. The flips at 30, 34, 38, 42 are
    not expected. After one skipped step the engine does not expect
    the flip again.
K2. v6.16x: frame 26 is UNOBSERVED. The flips at 30, 34, 38, 42
    are due and come exactly as expected. Frame 46 is UNOBSERVED.

Time (the one-flip stream, 150 to 1,200 frames):
T1. v6.16x is flat, within 20% of v6.15x per frame at 1,200 frames.

================================================================
v6.17 (as sent) and v6.17x (ARM) -- written 2026-12-10 13:30,
before either is built or run
================================================================
What the runs try to learn: what the sent UNOBSERVED_SPAN piece
does on the base v6.16x.

v6.17  = v6.16x + the piece as sent: the three fields in
         note_channel(), the sent overlay(), the flush at the end
         of run().
v6.17x = v6.16x + my form: the overlay of v6.16x stays (the
         DEDUCED lines, rule 37x, no confirmation added to a
         node). The UNOBSERVED lines of one sighting are joined
         into one UNOBSERVED_SPAN line. The span closes when the
         sighting comes as expected, or when the stream ends, as
         sent. The line holds the start, the end and the count of
         steps, and it is written under the channel that was due
         at the end of the span.
Machine limits: none set. Each runs once on yggdrasil: 18
specimens and 8 pictures.

S1. The sent overlay() takes (engine, frame, actual) and reads
    `closers`, which it does not have. Before any repair it raises
    a NameError at the first frame that comes exactly as expected
    with a sighting due. Checked on a made-up stream. It gets a
    repair: overlay() is given the closers, as in v6.16.
S2. v6.17 against v6.16x (the DEDUCED, PREDICTION_CONFIRMED,
    UNOBSERVED and UNOBSERVED_SPAN lines and the two counters taken
    out): 23 of 26 equal. Not equal: regular_flips, sphinx,
    line_twice. The sent overlay is the overlay of v6.16 as sent,
    not of v6.16x: it adds confirmations to nodes again (const 0
    26, the lion node and the human node 10, the first node of
    line_twice 10).
S3. v6.17: no UNOBSERVED line. 3 UNOBSERVED_SPAN lines: bars 2 (the
    bar, frames 7 to 15, under CH_0; the figure, frames 14 to 15,
    under CH_6), tall_bars 1 (frames 7 to 15, under CH_0). The
    name is the first channel of the group, because all three are
    written by the flush at the end.
S4. v6.17: the two counts of a divergence are in no line.
X1. v6.17x against v6.16x (the UNOBSERVED and UNOBSERVED_SPAN lines
    taken out): 26 of 26 equal.
X2. v6.17x: 3 UNOBSERVED_SPAN lines in place of 20 UNOBSERVED
    lines. bars: frames 7 to 15, 9 steps, under CH_5; frames 14 to
    15, 2 steps, under CH_11. tall_bars: frames 7 to 15, 9 steps,
    under CH_5.

Made-up streams (in no specimen set):
K1. Skipped step, v6.17x: one span of 1 step at frame 26, closed
    when the flip of frame 30 comes as expected; one span of 1
    step at frame 46, written when the stream ends.
F1. One flip in every frame, 600 frames, v6.17x: 1 UNOBSERVED_SPAN
    line (frames 6 to 599, 594 steps) in place of 594 UNOBSERVED
    lines.
T1. Time per frame: v6.17x within 10% of v6.16x at 1,200 frames.

================================================================
v6.18 (as sent) and v6.18x (ARM) -- written 2026-12-10 18:45,
before either is built or run
================================================================
What the runs try to learn: what the sent DEDUCED_SPAN piece does,
and what "came, moved" against "did not come" gives when it is
built.

v6.18  = v6.17x + the DEDUCED_SPAN piece as sent. The sent text
         fits the text of v6.17x; no repair is expected.
v6.18x = v6.18 + "came, moved". No code came for this piece (the
         code block of the paste holds only line numbers). My
         form: when a sighting of a signature comes on a node
         while that signature has an open run of unobserved steps,
         the pending sighting has come. The run is closed. If the
         sighting comes in a frame where it was due and the frame
         diverged, that frame is taken out of the run and one
         CAME_MOVED line is written: where it was expected, where
         it came, the move in bits. No search of the frame: the
         break step already gives the signature of what came.
Machine limits: none set. Each runs once on yggdrasil: 18
specimens and 8 pictures.

S1. v6.18 against v6.17x (the DEDUCED and DEDUCED_SPAN lines taken
    out): 26 of 26 equal.
S2. v6.18: 470 DEDUCED_SPAN lines in place of 889 DEDUCED lines.
    All lines: 2,872 to 2,453. By record: constant 31 to 1,
    complex_mosaic 99 to 1, many_parts 299 to 185, bars 15 to 7,
    regular_flips 31 to 17, sphinx 41 to 40, lion_human_horse 45
    to 44, text_page 15 to 15, true_xor_composed 15 to 15.
S3. Every DEDUCED_SPAN line opens back into the DEDUCED lines of
    v6.17x: the same node, the same four values, one per frame
    from start to end. Nothing is lost.
X1. v6.18x against v6.18 (the UNOBSERVED_SPAN and CAME_MOVED lines
    taken out): 26 of 26 equal.
X2. v6.18x, bars: 2 CAME_MOVED lines. Frame 7, on CH_5: expected at
    7943, came at 7346, moved by -597. Frame 14, on CH_11: expected
    at 14528, came at 14768, moved by +240. 2 UNOBSERVED_SPAN
    lines: frames 8 to 15 (8 steps) and frame 15 (1 step).
    tall_bars: 1 CAME_MOVED line (frame 7: expected at 7207, came
    at 7378, moved by +171) and 1 span, frames 8 to 15 (8 steps).
    No CAME_MOVED line in any other record.

Made-up streams (in no specimen set):
F1. One flip in every frame, 600 frames, v6.18: the DEDUCED lines
    are not joined there. 595 DEDUCED_SPAN lines for 599 DEDUCED
    lines. The name of the due sighting is in the line, and it
    changes in every frame.
F2. The same stream, v6.18x: 594 CAME_MOVED lines and no
    UNOBSERVED_SPAN line (v6.17x: 1 span of 594 steps).
K1. Skipped step, v6.18x: the same two spans as v6.17x (frame 26,
    closed by the flip of frame 30 that comes as expected; frame
    46, written at the end). No CAME_MOVED line.
T1. Time per frame at 1,200 frames: both within 10% of v6.17x.
