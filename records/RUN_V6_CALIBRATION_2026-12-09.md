# RUN_V6_CALIBRATION 2026-12-09: first build of the v6.0 engine

## What Turtle passed in
1. The v6.0 pseudocode, the canonical spec and the theory writeup.
2. A v6.0 Python file from the same source.

## The pasted Python file, run as it is
- It compiles. 41 of its subroutines are unwritten (each returns an
  empty list, None, False or an empty dict).
- It does not finish. It was stopped at a 20-second limit with no
  output. The focus loop on the first frame of the first specimen
  never ends: propose() returns nothing on every turn and exhausted()
  returns False on every turn. Checked directly: 200 turns, no exit.
- One element of its log is a byte, not a bit. The spec says the
  substrate is a bitstream.

## What this run is trying to learn
Does a first working build of the same pseudocode recover specimens
of known structure, rebuild them bit for bit from what it stores,
hold a single flip as a one-off without dropping the standing
structure, and refuse to find structure in noise.

## The build: difference_engine_v6_build1.py
Section numbers follow the pseudocode. v4.x is untouched.

As written in the pseudocode: content addressing, data structures,
bit log, store, records, generate, the acceptance tests (exact
regeneration and compression), residual, break routing, comparison
test, the status life cycle read by matching, export of the tree and
the waiting register, main loop order, the six specimens.

Claude's decisions, labeled (the fills for the unwritten core):
- One log element is one bit. Bytes enter most significant bit first.
- A frame is a fixed span of 1,024 bits. Chunking is not searched.
- Description length is counted as the pseudocode compares it: one
  character of the serialized structure against one bit of evidence.
- Operator "point" (ones at listed positions) for a one-off event.
- Detection: const; then the smallest lag whose lag XOR is zero; then
  a short list of points; then one level of "best lag, then structure
  in the residual".
- When one frame shows no structure, the span widens back to the
  first unresolved placeholder and detection runs again.
- Every standing hypothesis is tried on every new frame.
- A new hypothesis is run on every open placeholder (bind or sharpen).
- random_noise uses seed 0. flip changes one bit.
- Specimen 7, long_period, is mine: a 1,500-bit motif repeated to
  16,384 bits (the spec's "placeholder requiring later resolution").

Not built in this version: coarse (downsampled) views and the
coarse-to-fine search, deterministic and stochastic channels, the
difference-depth loop past one residual level, forward chaining, the
rebuild branch of placeholder interrogation, superposition
decomposition in the comparison test.

## Prediction (written first: PREDICTION_2026-12-09_v6_calibration.md)
V1-V7, one per specimen. See the grades below.

## Measured record (one run, 28.5 seconds in all)
specimen       bits    hypotheses held                     status   conf  breaks  rebuilt exactly  description
constant       32,768  const 0                             ACTIVE    31     0     32,768           53 chars
periodic       16,384  period, motif 10100101              ACTIVE    15     0     16,384           77 chars
interleaved    16,384  period, motif 1111000000001111      ACTIVE    15     0     16,384           85 chars
xor_composed    8,192  period, motif 0110                  ACTIVE     7     0      8,192           73 chars
single_flip    32,768  const 0  + one-off: point at 16384  BOUNDED   30     1     32,768          111 chars
random_noise   32,768  none                                --        --    --          0            0
long_period    16,384  period, motif of 1,500 bits         ACTIVE    13     0     16,384        1,569 chars

Named unknowns (placeholders):
- random_noise: 32 minted, 0 resolved, 32 exported in the waiting
  register. First entry: "regenerates bits 0..1023 exactly; is
  described in fewer than 1,024 characters"; ruled out: const, exact
  period up to 512, a short list of points, best lag plus a
  structured residual; best lag 503 still differs on 242 positions.
- long_period: 2 minted (frames 0 and 1), both resolved at frame 2 by
  the hypothesis found on the widened span.
- All other specimens: 0.

Time: random_noise took 28.4 seconds. Every other specimen took under
0.1 second.

## Predictions graded
V1 to V7: all RIGHT. V8 (not predicted): after long_period's two
placeholders resolved, their two bench entries were still on the
bench. The bench is written and never updated in this build.

## Interpretation
- The acceptance test works as the theory states it. Six specimens
  are rebuilt bit for bit from a description 10 to 600 times smaller
  than the bits. Noise is not rebuilt and nothing is accepted for it.
- A break did not remove the standing structure. The single flip is
  held as a one-off on its own frame, the constant hypothesis stays,
  marked BOUNDED, and keeps confirming.
- The named unknown works as Turtle defined it. It has a shape, it is
  not a guess, it is exported as a question, and later evidence
  resolved it (long_period) or did not (noise).
- "interleaved" and "xor_composed" do not test what their names say.
  At the bit level each one is a plain short period, and the engine
  found the plain period. No interleave or XOR detection was needed.
- Seven predictions of seven held. That says the specimens are easy.
  It says nothing yet about structure outside the four operators.

## Other readings the same record supports
- The description unit is generous (one character counts as one bit).
  With 8 bits per character the six given specimens would pass the
  same way, and long_period would not pass until about 13 frames
  are in (by arithmetic, not run).
- The 28 seconds on noise is the widening search. Its cost grows with
  the square of the open span. That is the budget policy the spec
  marks as a veto point.
- The frame size of 1,024 bits decides what one frame can show. A
  period longer than 512 bits is found only after widening.

## Ideas (one sentence each, Turtle decides)
- Specimens that need composition, for example the XOR of a 61-bit
  and a 67-bit period, would show where detection stops.
- The text, forest and sky streams could enter this engine as bits.
- The bench could drop an entry when its placeholder resolves.
