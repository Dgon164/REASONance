# Prediction, written before any run of the sandbox

Written 2026-12-12, from a reading of the text of `difference_engine_v6_18x.py`. No engine run on a board came before this file. (One thing was worked out from the world alone, with no engine: which cells fall in which frame.)

## What the runs try to learn

1. What v6.18x, unchanged, holds of a made board: a still board, a car that moves, a block that is pushed, a pointer, a covered lens, and a block that is moved while the lens is covered.
2. How much one decision of mine changes that: the length of a tick.

## The two runs

Both use the same engine file, the same board and the same session (`session_first.py`). One thing differs.

| Run | Camera slot | Tick | A tick in rows of 200 |
|---|---|---|---|
| `first` | 40 frames | 41 frames = 41,984 bits | 209 rows and 184 bits |
| `first_x` | 49 frames | 50 frames = 51,200 bits | 256 rows, no rest |

`first` is the plain layout: each slot is filled to a whole number of frames. `first_x` adds 9 frames of 0 to the camera slot, so that a tick is also a whole number of rows. Both layouts are my decisions.

## Decisions of mine in the sandbox (all listed in the files too)

- Board 200 x 200 cells. Things are rectangles. Kinds: ink, block, pointer, car.
- Motor words U, D, L, R, H. One word moves the car 4 cells. The car pushes one block.
- Camera: 1 bit for each cell, 1 when the cell is not white. A covered lens gives 1 for every cell. Colour does not reach the engine.
- Motor: the 8-bit code of the letter, at the start of a 1-frame slot.
- Order in a tick: the world steps, the hand acts, the sensors take the tick.
- The motor word comes from the script. The engine has no output.
- The board and the session of `session_first.py`.
- The Stream object in `loop.py` copies `engine.expected` before each frame, for the screen page. Nothing goes back into the engine.

Machine limits: none set. A shell call on yggdrasil stops at 180 seconds. If a run needs more, I start it as a background job. If that does not work, I will say so before the run and cut the number of ticks.

## What I expect in run `first` (tick = 41 frames)

**P1. The vertical ink line becomes a period node in tick 0.** The frames that hold only the line have 5 or 6 points, 200 bits apart. The engine reads each one as a period of 200. The 5th such frame is frame 16. There the sighting becomes DETERMINISTIC with a step of one frame, and a period node is made.

**P2. The same line makes a new period node in each of ticks 1 to 24.** A period is written from position 0 of the stream. A tick is 41,984 bits, and 41,984 = 209 x 200 + 184. So the node of one tick puts its line 16 columns to the right in the next tick. In tick 25 the line is on the place of the node of tick 0 again. I expect 25 period nodes and no new one from tick 25 on.

**P3. The horizontal ink line is accepted once.** In tick 0 its 160 points cost 1,011 characters, which is less than 1,024. In tick 1 the same points cost 1,171 characters. From tick 1 on, that frame goes to the bench for every root, at every tick where the lens is open.

**P4. A block that is alone in its rows becomes DETERMINISTIC on const 0 at tick 4**, with a step of one tick (block_B, frames 29, 30, 31).

**P5. The expected frame of const 0 is exact 16 times, all in tick 0.** After the line sighting is DETERMINISTIC it stays due at every frame, to the end of the run. Each tick adds one more line that stays due. So const 0 expects lines that are not there, in every frame.

**P6. Roots.** const 0, 25 period nodes, and const 1 (P9). About 27 roots at the end. Each root takes every frame that no root rebuilds, so one such frame gives about 26 channels.

**P7. CAME_MOVED.** About 300 lines, all on const 0. Exactly 3 have `moved_by` -30 (P10). All the others have `moved_by` 0: the thing came where it was due, but the frame differed from the expected frame because of other things that were still due.

**P8. UNOBSERVED_SPAN.** At tick 37, 9 lines of 6 steps on const 0 (the things that were due while the lens was covered and came again). Several hundred more lines are written when the stream ends, from sightings that stay due and never come.

**P9. The covered lens.** At tick 31, frame 4, a const 1 node is made. It rebuilds the dark frames. The dark sighting then stays due at every frame on const 0, and each period node gets a sighting of the same kind. So after the lens is uncovered at tick 37, every root still expects a dark frame at every frame. No expected frame is exact from tick 37 to the end.

**P10. The block moved under cover.** At tick 37 the store writes 3 CAME_MOVED lines for block_B on const 0, one for each of its frames, each with `moved_by` -30. That is 30 columns to the left in the same rows. From tick 38 the due mark of block_B on const 0 is at the new place.

**P11. The car.** While the car moves, frames 19 and 20 hold a new signature at every tick, because the car shares those rows with block_A and the line. No line in the store says that the car moved. The word R becomes DETERMINISTIC at tick 14. From tick 15 both H and R are due at the motor frame, and the expected motor frame of const 0 is never one word again.

**P12. The pointer** (put at tick 22) becomes DETERMINISTIC on const 0 at tick 26, in its two frames (33 and 34).

**P13. Frame 20 after the drive** holds 114 points. On const 0 it is accepted at ticks 22 and 23 (963 characters) and not from tick 24 (1,077 characters, because the positions then have 7 digits). The period node whose line is on the real line has 108 points left in that frame. By my count that is 1,023 characters, one less than the limit, so that one root still takes it.

**P14. Frames rebuilt exactly at the end:** 1,887 of 1,927. The 40 others are the frame of the horizontal line, at ticks 1 to 30 and 37 to 46. (1,870 if the 108 points of P13 are not accepted.)

**P15. Time.** Minutes, not seconds. The time for one tick grows through the run: the last 10 ticks take more than 10 times the first 10. Causes, by my reading: about 26 roots each write an expected frame for every frame, each with up to 25 lines that are still due; and at each bench frame each root walks every frame of the stream.

**P16. Count of exact expected frames, all roots:** about 590 (const 0: 16; period nodes: about 343; const 1: 229). I am not sure of this number.

## What I expect in run `first_x` (tick = 50 frames)

**X1. One period node for the vertical line**, made in tick 0 at frame 16. No other period node. Three roots at the end: const 0, the line node, const 1.

**X2. The horizontal line:** as P3. Accepted in tick 0 only, then the bench.

**X3. The line node holds the board.** Its own marks (each frame with the line taken out) have the same signature at every tick, so they become DETERMINISTIC at tick 4. From tick 5 to tick 10, the expected frame of the line node is exact for 21 of the 50 frames of each tick: every frame that holds a mark, but not the frame of the horizontal line.

**X4. The line has no ends in the store.** The 28 empty frames of a tick are expected with 5 or 6 points in column 100, by both roots. So the expected picture shows the line from the top of the board to the bottom.

**X5. const 0:** its expected frame is exact on the 12 line frames of each tick up to tick 30, and nowhere else after tick 0.

**X6. The covered lens:** as P9. After tick 37 both roots expect a dark frame at every frame. No expected frame is exact from tick 37 on.

**X7. The block moved under cover:** 6 CAME_MOVED lines with `moved_by` -30 at tick 37: 3 on const 0 and 3 on the line node.

**X8. CAME_MOVED in all:** about 440 lines. 6 with -30, the others 0.

**X9. Frame 20 after the drive:** const 0 never accepts it (1,077 characters from tick 22). The line node accepts it (108 points, 1,023 characters).

**X10. Frames rebuilt exactly:** 2,310 of 2,350.

**X11. Time:** seconds. The time for one tick stays about the same through the run, up to the cover.

## What I do not expect either run to hold

- A line that says the car moved, or where it went.
- A tie between a motor word and a move.
- A tie between the pointer and anything else.
- Rows and columns. Every place in the store is a place in the stream.

## Note added 09:16, before the runs. No prediction above is changed.

- A background job does not stay alive on yggdrasil after the shell call ends (tested with a job that only waits). So a long run is done in pieces of less than 180 seconds. The loop saves the whole state after a tick and the next call goes on from there.
- For that, the loop needs to give the engine one frame at a time and to write the end-of-stream lines once. `difference_engine_v6_18s.py` is v6.18x with `run()` cut into `step()` and `finish()`. No rule is changed.
- Checked on a different, small board (`session_check.py`, 9 ticks), which is not read for results: a run in 4 pieces gives the same lines as a run in one piece, and v6.18s gives the same lines as v6.18x.
- The 26 specimen records are compared between v6.18x and v6.18s on yggdrasil before the runs.
