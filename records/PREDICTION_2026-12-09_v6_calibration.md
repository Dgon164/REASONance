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
