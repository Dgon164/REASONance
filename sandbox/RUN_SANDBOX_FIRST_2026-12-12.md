# Sandbox, first session: record of the runs (2026-12-12)

The prediction is in `PREDICTION_2026-12-12_sandbox_first.md`. It was written before any run on a board.

## 1. What ran

- **Machine:** yggdrasil (the Linux VM, 4 processors, Python 3.10.12, no GPU).
- **Engine file:** `difference_engine_v6_18s.py`. It is v6.18x with `run()` cut into `step()` and `finish()`. No rule is changed. Before the runs, the 26 specimen records were made again with both files on yggdrasil: 26 of 26 are equal.
- **World, sensors, loop:** `world.py`, `sensors.py`, `loop.py`. Every decision in them is mine and is listed at the top of each file.
- **Session:** `session_first.py`. 47 ticks. A still board; the car goes right for 12 words and pushes block_A; the pointer is put down; the lens is covered for 6 ticks; block_B is moved 30 columns left under the cover; the lens is uncovered.
- **Two runs. One thing differs: the length of a tick.**

| Run | Camera slot | One tick |
|---|---|---|
| `first` | 40 frames | 41 frames = 41,984 bits = 209 rows of 200 and 184 bits |
| `first_x` | 49 frames (9 added frames of 0) | 50 frames = 51,200 bits = 256 rows of 200 |

- **Machine limits:** none set. `first` ran in one piece.
- **What happened to `first_x`, in order:**
  1. The engine stopped with an error in tick 41. My loop had no code to write out a stopped run, so nothing was written.
  2. I added that code (it only writes records; the check board gives the same lines with it). I ran `first_x` again. Python itself stopped with a segmentation fault after tick 20, 15 seconds in. I do not know why.
  3. I ran the same command again. It went to tick 41, the engine stopped with the same error at the same frame, and the record was written. That is the record below.
  Nothing in the engine, the world, the sensors or the session was changed between these three.

## 2. The measured record

### 2.1 The engine stopped in `first_x`

Tick 41, frame 30 of the tick (2,081 frames taken). `KeyError: 'motif'` in `compare_held_patterns`, in the piece that compares two period nodes ("the same bits, turned", change 29 of v6.10). Frame 30 holds 6 rows of block_B at its new place. At the 5th sighting the engine made a period node for it (HYP_95). It found that HYP_95 is the node of the old place (HYP_12) moved by 170 bits, and 170 = 200 - 30. It wrote HYP_95 as a reference to HYP_12. The same loop then asked HYP_95 for its motif for the next pair. A reference has no motif.

Run `first` did not reach this: there, each new period node met only one other period node.

Ticks 0 to 40 of `first_x` are complete and are used below.

### 2.2 Totals

| | `first` | `first_x` (ticks 0 to 40) |
|---|---|---|
| Frames taken | 1,927 | 2,081 |
| Frames rebuilt exactly | 1,887 | 2,046 |
| Seconds in the engine | 107.5 | 63.9 |
| Seconds for one tick: tick 0, tick 30, last tick | 0.1, 3.5, 5.2 | 0.0, 3.4, 5.9 |
| Peak memory | 158.5 MB | 101.2 MB |
| Nodes that are not parts | 49 | 54 |
| Period nodes among them | 1, and 24 written as "that node, moved" | 4 |
| Parts | 336 | 42 |
| Channels | 12,304 | 8,029 |
| Bench entries | 915 | 681 |
| Lines in the store | 87,745 | 54,897 |
| Roots that write an expected frame: tick 0, tick 30, last tick | 2, 26, 48 | 2, 31, 51 |

### 2.3 How much of a tick some root expected exactly

For each frame, the page takes the root whose expected frame differs least from the frame that came ("the nearest root"). The count is the frames where that root is exact.

| Tick | What the board does | `first` | `first_x` |
|---|---|---|---|
| 8 | still | 7 of 41 | 49 of 50 |
| 20 | the car pushes block_A | 7 of 41 | 45 of 50 |
| 30 | still, pointer on the board | 0 of 41 | 47 of 50 |
| 34 | lens covered | 39 of 41 | 48 of 50 |
| 38 | lens open again | 17 of 41 | 38 of 50 |
| 40 | lens open | 17 of 41 | 38 of 50 |

At tick 30 in `first`, the nearest root expects one line from the top of the board to the bottom, near the right edge, and nothing else. At tick 30 in `first_x`, the nearest roots expect the vertical line, both blocks, the car and the pointer. They do not expect the horizontal line (frame 7) and they are wrong in 36 bits of frame 19 and 2 bits of the motor frame.

At ticks 38 and 40 in `first_x`, the 12 frames that are not exact are the frames that hold a block, the car, the pointer, the horizontal line, an end of the vertical line, or the motor word. In `first`, the 17 exact frames are the empty ones.

### 2.4 The vertical ink line

- Both runs: a period node of 200 bits (HYP_1), made in tick 0 at frame 16.
- `first`: one new root for the same line in each of ticks 1 to 24, each made at frame 16. The engine wrote each as "HYP_1, moved" (24 SAME_AS_MOVED lines). No new one from tick 25. Roots: 26 from tick 24 to tick 30.
- `first_x`: no second node for the line.

### 2.5 The horizontal ink line (160 cells, frame 7)

Both runs: a channel at tick 0. The bench at every later tick with the lens open (`first`: 40 ticks; `first_x`: 34 ticks). During the cover the frame is dark and a root takes it.

### 2.6 const 0 (HYP_0)

- `first`: its expected frame is exact 16 times, all in tick 0. It holds 25 period sightings (one for each line node) that are due at every frame. In the motor frame it expects `01000000` and 31 more ones at tick 5; `00010010` and 81 to 127 more ones at ticks 15 to 30; `11101101` and 889 more ones from tick 31 to the end. None of these is a motor word. After the lens is uncovered it expects about 36,100 bits per tick that do not come.
- `first_x`: exact on 16 frames in tick 0, then on the 12 line frames of every tick (ticks 1 to 30 and 37 to 40). In the motor frame it expects `01001000` (the word H) and 5 more ones, at every tick looked at. It does not expect dark after the cover.

### 2.7 Things that moved

- **block_B, moved under the cover (both runs):** one CAME_MOVED line at tick 37 on HYP_0, frame 29: moved by -30 bits. On the board that is 0 rows and 30 columns to the left. Frames 30 and 31 gave no such line. In `first_x` the same move was found a second way at tick 41, in frame 30, by the comparison of period nodes (2.1). That is the step where the engine stopped.
- **block_A, pushed by the car (`first_x` only):** four CAME_MOVED lines on the line node HYP_1, frame 21, at ticks 19, 20, 21, 22: moved by +4 bits each. On the board that is 0 rows and 4 columns to the right. `first` has no such line.
- **The car:** no line in either run.
- CAME_MOVED in all: `first` 238 (237 say "moved by 0"); `first_x` 318 in ticks 0 to 40 (313 say "moved by 0").

### 2.8 The covered lens

- Both runs: a const 1 node, made at tick 31, frame 4.
- Things that were due during the cover and came again at tick 37 (UNOBSERVED_SPAN lines of 6 steps): `first` 7, all on HYP_0 (frames 11, 19, 21, 27, 29, 33, 34); `first_x` 18, in the same 7 frames (HYP_0 3, HYP_1 6, HYP_12 5, HYP_5 2, HYP_55 2).
- `first`: 355 UNOBSERVED_SPAN lines are written when the stream ends, for sightings that stayed due and never came.

### 2.9 New roots made by the comparison test

When a root finds no structure in what a frame leaves over, the comparison test takes the frame itself as a challenger. It makes a node from the frame's points and gives that node every frame of the stream that it rebuilds. A list of points gives 0 outside its points, so the node gets every empty frame.
- `first`: 22 such nodes, from tick 31 on (frame 39 under the cover, and the motor frame).
- `first_x`: 80 BOUNDARY lines, from tick 5 on (frame 19: 46; frame 39: 24; the motor frame: 10).
These nodes are roots. After the cover they are the roots that expect the empty frames exactly.

### 2.10 Time

Seconds for one tick, `first`: 0.1 (tick 0), 0.8 (tick 10), 2.3 (tick 20), 3.5 (tick 30), 1.6 (ticks 31 to 36), 4.4 (tick 37), 5.2 (tick 46). `first_x`: 0.0, 0.8, 1.3, 3.4, 0.9 (cover), 5.0 (tick 37), 5.9 (tick 40). I did not measure which subroutine takes the time.

## 3. The prediction against the record

| | Predicted | Measured |
|---|---|---|
| P1 line node in tick 0 at frame 16 | yes | right |
| P2 a new line node in each of ticks 1 to 24, none after | 25 | right (24 of them written as "HYP_1, moved") |
| P3 horizontal line accepted once | yes | right |
| P5 const 0 exact 16 times, all in tick 0 | 16 | right |
| P6 about 27 roots at the end | 27 | wrong: 48. I did not see the nodes of 2.9. |
| P7 about 300 CAME_MOVED, 3 with -30 | 300 / 3 | wrong: 238 / 1 |
| P9 const 1 at tick 31 frame 4 | yes | right |
| P9 no exact expected frame after tick 37 | none | wrong: the nodes of 2.9 are exact on the empty frames |
| P10 three lines of -30 for block_B | 3 | wrong: 1. At the new column, frame 30 holds 6 rows and frame 31 holds 3. Only frame 29 kept its shape. |
| P13 frame 20 is a list of points near the size limit | | wrong: the engine reads frame 20 as a period of 200 |
| P14 frames rebuilt: 1,887 | 1,887 | right |
| P15 minutes; last 10 ticks more than 10 times the first 10 | | 107 seconds; 15 times |
| P16 exact frames: const 0 16, line nodes 343, const 1 229 | | each right; the total is wrong (3,622) because of 2.9 |
| X1 one period node, three roots | 1 / 3 | wrong: 4 period nodes, 51 roots at tick 40 |
| X2 horizontal line | | right |
| X3 line node exact on 21 of 50 frames, ticks 5 to 10 | 21 | 20, 21, 21, 21, 21, 20 |
| X5 const 0 exact on the 12 line frames to tick 30 | | right; also at ticks 37 to 40, which I did not expect |
| X6 every root expects dark after the cover | | wrong for const 0; right for the line node (0 exact after tick 37) |
| X7 six lines of -30 | 6 | wrong: 1 |
| X11 seconds, flat | | wrong: 64 seconds, and the time for a tick rises |
| The engine stops with an error | not predicted | it stopped in `first_x` |
| No line says that the car moved | | right for the car. Not predicted: the four +4 lines for the pushed block in `first_x`. |

## 4. Interpretation

**What it found.** The vertical line, as a period of 200. In `first_x` also the rows of a block as a period of 200 (frames 20 and 30). So the width of the board is in the store, as the length of its period nodes. It found that block_B came back 30 columns to the left, and in `first_x` that block_A went 4 columns right at each of four ticks. In `first_x`, by tick 8, some root expects 49 of the 50 frames of a tick exactly.

**What it did not find.** The horizontal line: 160 points cost more characters than the frame has bits, from tick 1 on. The move of the car. A tie between a motor word and a move. In `first`: that the line of this tick is the line of the last tick at the same place on the board.

**What it used.** In `first_x` the line node takes the line out of each frame. What is left over is the block rows alone, and those keep one signature when the block moves. That is why the +4 lines exist there and not in `first`.

**What it did not use.** The CAME_MOVED lines. Nothing reads them. And "HYP_1, moved": in `first` the engine wrote that 24 nodes are one node at 24 places, and still kept 25 roots that each write an expected frame.

**Close but not associated.** block_B after the move: frame 31 then holds 3 rows, the same shape as frame 29. The engine put the two in one group, the steps of that group were no longer even, and it stopped expecting the group.

**Associated but wrong.** A period has no ends in the store, so the line node expects the line in every frame of the tick. A dark frame under the cover is a sighting with a step of one frame; in `first` it stays due on const 0 at every frame to the end. H and R are both due at the motor frame in `first`, so const 0 never expects one word.

**Right but used wrong.** "Still pending, not failed" held the pointer and block_B through the cover: they were due for 6 ticks and came again. The same rule keeps a thing due that was replaced: the old place of the car, the word R after the car stopped, the dark frame after the lens was opened.

**Wrong but used right.** The nodes of 2.9 are given empty frames as evidence, which is a wrong reading. But they hold nothing that is still due, so after the cover they are the only roots in `first` that expect an empty frame exactly.

**On the tick.** The same engine and the same board give 0 of 41 exact frames at tick 30 with one layout and 47 of 50 with the other. The engine writes a period from position 0 of the stream. A tick that is not a whole number of rows moves every row against that position.

## 5. Other readings that the same record supports

- The gap between the two runs can mean "a tick must be a whole number of rows". It can also mean "a period written from position 0 of the stream is the wrong form for a thing on a board". The record fits both.
- The rise of the time for a tick can come from the count of roots, or from subroutines that walk the whole stream. The record does not separate them.
- The exact frames after the cover can be read as "the store came back", or as "new nodes that hold nothing". In `first` the nearest root expects an empty board there.
- The stop in `first_x` can be read as a fault in one loop, or as a sign that "this node is that node, moved" needs one place in the engine that all loops respect.

## 6. What is not in this pass

- The engine has no output. The motor word comes from the script.
- The hand is a script. It is not a mouse.
- No microphone slot. No colour for the engine (1 bit for each cell).
- No soft thing. Softness has no sensor.
