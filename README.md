# REASONance

REASONance is an engine that reads a raw stream of bits. It builds a store of the structure it finds in the stream, by itself. It keeps an exact record of what it knows and of what it does not know.

The name joins "reason" and "resonance".

Earlier working name: the Difference Engine. The engine files keep that name in their file names and headers.

This is research in progress. The files here are the working record: every engine version, every prediction, and every run record.

## How the engine works, in short

- The stream comes in frames of 1,024 bits. Nothing is done to the stream before the engine reads it.
- For each frame the engine asks the nodes it holds to rebuild the frame, bit for bit.
- When no node can, it looks for structure: a constant, a period, two periods joined by XOR, a short list of points.
- A structure is kept only when it rebuilds the bits exactly and is shorter than the bits.
- A frame that breaks a node is not thrown away. The difference is searched for structure too.
- A difference seen once is held as an observed unknown, with a count. At 5 sightings it is promoted.
- What the engine cannot describe stays in a register of named unknowns. Each one has a shape.
- A node can be made from parts of other nodes.
- A secondary loop compares the patterns the engine holds with each other. One shape held at 5 places is minted as a part. A pattern that holds a part is written as a reference to that part, with its place.
- Before each frame comes, every root node writes the frame it expects. When the frame comes, the engine compares the two, bit for bit (from v6.13).
- The secondary loop does not compare every pattern with every other. It takes what is new, and a random sample of the rest (from v6.15x).
- A sighting that comes at even steps is due at its next step. A due sighting that does not come stays due. It is recorded as unobserved, not as failed (from v6.16x).
- When a due sighting comes at another place, the engine writes where it was expected, where it came, and by how much it moved (from v6.18x).

## To run

Python 3.10 or later. numpy is optional.

One engine file runs by itself on its own specimens:

    python difference_engine_v6_18x.py

All specimens and all pictures, each in its own process:

    python run_all.py difference_engine_v6_18x.py runs/v6_18x --pictures picture_specimens.py

One record per specimen is written to the out folder as `<name>.json`. To check that two runs gave the same record:

    python run_all.py --compare runs/A runs/B

## Files

- `difference_engine_v6_build1.py`, then `v6_1` to `v6_18`: one file per version. Each is a copy. No earlier file was changed.
- Files with an `x` (`v6_11x`, `v6_12x`, `v6_14x`, `v6_15x`, `v6_16x`, `v6_17x`, `v6_18x`): a second form of that version, run beside it for contrast. The run record of the version says how the two differ.
- `difference_engine_v6_10f.py`, `difference_engine_v6_10g.py`: v6.10 with speed changes only. Their record is equal to v6.10.
- `difference_engine_v6_13c.py`: v6.13 with one count read directly. Its record is equal to v6.13.
- `difference_engine_v6_18s.py`: v6.18x with `run()` cut into `step()` and `finish()`, so that a loop can give the engine one tick at a time. No rule is changed. Its record is equal to v6.18x.
- The latest version is v6.18x. See `records/RUN_V6_18_2026-12-10.md`. The sandbox uses v6.18s.
- `CURRENT_TEXT_V6_17X.md`, `CURRENT_TEXT_V6_18X.md`: the exact text of the subroutines that write and compare the expected frame, and of the main loop.
- `steps_v6_15/`, `steps_v6_16/`: engine files that hold one change of those versions at a time. They were run to see what each change does.
- `mosaic_specimens.py`: two more specimens. The same text is in the engine files from v6.16x on.
- `sandbox/`: a made board that stands in for a whiteboard, a camera and a small car. It holds the world, the sensors, the tick loop, the first session, its prediction and its run record. See `sandbox/README_SANDBOX.md`. The screen pages (`SCREEN_*.html`) are made by `make_screen.py` from a run. They are not kept here.
- `picture_specimens.py`: 1-bit pictures and the sensor (rows in order, one bit per pixel).
- `pictures_fed_to_v6_10.png`: what seven of the pictures look like.
- `run_all.py`: the runner.
- `time_table.py`: measures which version of one timed job is faster on this machine. It writes `time_table.json`, one table for each hardware signature. That file is made on each machine and is not kept here.
- `records/`: the run records of the versions, the prediction file, and one update note.

## How the work is done

- Each version is a copy of the one before it, with its changes listed at the top of the file.
- Every prediction is written before its run. Each run is made once. Nothing is changed after the output is seen.
- Each run record gives: what ran, the measured record, the interpretation, other readings of the same record, and how the predictions came out.
- A failure is a result. It is recorded, not patched.

## Who

Theory and direction: Turtle (GitHub: Dgon164). The code was written with Claude.
