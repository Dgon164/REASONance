# ENGINE UPDATE: Difference Engine v6.10
2026-12-09. One run on yggdrasil, 16 specimens and 7 pictures. Speed work is not in this note.
The run used the fast copy. Its record is equal to plain v6.10 on 23 of 23.

## What is in v6.10
- The five sent pieces of v6.9: reference with an offset, the same written form is the same node, the wide window reaches back from the current frame, a young node is provisional, a motif may be a structure.
- The secondary loop (Turtle: "identifying the local patterns, then comparing the local patterns to each other... a subset within a larger tree"). After every frame the engine compares the lists of points it holds. One shape held at 5 places is minted as a part. Each part is put to each held pattern at every lag. What holds what is recorded. A pattern is rewritten as references only when that is shorter.

## Record: the 16 specimens
| specimen | what the engine holds at the end | bits rebuilt |
|---|---|---|
| constant | one node: const 0 | all |
| periodic | one node: period, 8-bit motif | all |
| interleaved | one node: period, 16-bit motif | all |
| xor_composed | one node: period, 4-bit motif | all |
| true_xor_composed | one node: xor(period 61, period 67) | all |
| two_descriptions | a 504-bit period that contains xor(period 63, period 72) | all |
| two_descriptions_flip | the same, and 1 observed unknown (count 1, not classified) | all |
| single_flip | const 0, and 1 observed unknown (count 1, not classified) | all |
| irregular_flips | const 0. The first flip is a node of its own. The 5 later flips give 9 sightings, STOCHASTIC. A part of one point is minted. | all |
| regular_flips | const 0. The first flip is a node of its own. The 7 later flips give 13 sightings, STOCHASTIC. A part of one point is minted. | all |
| long_period | found at frame 2: period, 1,500-bit motif | all |
| late_long_period | found at frame 10. The 8 noise frames before it stay open unknowns. | 8,192 of 16,384 |
| random_noise | nothing accepted, 32 open unknowns | 0 of 32,768 |
| sphinx | lion, human, and a third node made only of references: the lion's 61-bit part with the human's 73-bit part. Both readings of the break are recorded. | all |
| sphinx_uneven | the same three nodes, with the sphinx at uneven times | all |
| lion_human_horse | three nodes, one for each | all |

## Record: the 7 pictures
| picture | what the engine holds at the end | characters | bits rebuilt |
|---|---|---|---|
| stripes_vertical | one period, motif 11110000 | 77 | all |
| checkerboard | one period with a 1,024-bit motif. Not two layered periods. | 1,093 | all |
| line_twice | node 1: period 129. Node 2 = node 1, moved by 65 bits. | 1,274 | all |
| stamps | The stamp is minted as a part at the 5th place. Its shape is written one time, with 23 references. The two-stamp frame = the part at two places. | 2,526 | all |
| bars | Part I (the bar) is minted. Part II (bar, gap, bar) is minted. II holds I at 0 and at 320 bits (10 lines lower). Each bar = I at a place. Each figure = II at a place. | 1,332 | all |
| text_same_line | one period with a 512-bit motif: the whole line of text. No node for a letter. | 581 | all |
| text_page | one node from frame 0 (1,012 characters for 1,024 bits, never confirmed), 15 open unknowns. No letter found. | 1,012 | 1,024 of 16,384 |

## Interpretation
What the engine does now:
- It finds a fill, a period, and two periods layered by XOR.
- It makes a node from parts of other nodes (the sphinx).
- It holds a deviation as an observed unknown, counts it, and promotes it at 5 sightings, at any spacing.
- It records every reading of a break (one per root) and still makes one node for one thing.
- It finds a long period that starts late.
- It finds a shape that repeats at different places, mints it, and writes it one time.
- It finds a part inside a larger pattern (two stamps in one frame) and a part inside a part (I inside II).
- It finds that one period node is another one, moved.

What the record shows it does not do:
- Order inside one pattern. Part I is a flat list of 8 points. Nothing records that they are 32 apart.
- Letters. A letter is never held as a list of points, so the loop never compares it.
- The checkerboard as two layers.
- The reference-finder of v6.9 made 0 references. No period has a structure as its motif.

Three faults in the counts and the evidence:
- One event is counted one time for each root. On stamps, 5 events made 12 channels. The two-stamp frame reached the count of 5 from one frame.
- A node that is a list of points gives zeros on every other frame. So every empty frame confirms it. The node "point at [3100]" has 23 confirmations.
- A break in the first 4 frames becomes a new node, not an observed unknown, because the first node is still provisional.

## Other readings the same record supports
- Every pattern lies inside one frame. A pattern across a frame edge was not run.
- The mint count is over places, not over channels. Counted over channels, the two-stamp frame would be a part after one sighting.
- "Rewrite only when shorter" turns on the count of characters. A reference costs about 88. A shape of fewer than about 6 points is cheaper as a list, so it keeps its old writing.
- The operator "a part, moved by k" was given to the engine. The engine did not invent it. What it does by itself is find the repeat and build the tree.

## Predictions
All written before the runs. All right for v6.9 and v6.10. One result was not predicted: the four figures seen before part II was minted keep two links, one to I and one to II.

## Offers (Turtle decides)
1. Run the same comparison on a pattern against itself, moved. That is the step that would find "8 marks, 32 apart" inside I. To write it short the engine also needs a part that starts and stops.
2. Count a break that is recorded on several roots as one sighting.
3. Leave a frame out of a node's evidence when the node writes no 1 in it.
