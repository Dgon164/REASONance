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

## To run

Python 3.10 or later. numpy is optional.

One engine file runs by itself on its own specimens:

    python difference_engine_v6_12.py

All specimens and all pictures, each in its own process:

    python run_all.py difference_engine_v6_12.py runs/v6_12 --pictures picture_specimens.py

One record per specimen is written to the out folder as `<name>.json`. To check that two runs gave the same record:

    python run_all.py --compare runs/A runs/B

## Files

- `difference_engine_v6_build1.py`, then `v6_1` to `v6_12`: one file per version. Each is a copy. No earlier file was changed.
- `difference_engine_v6_11x.py`, `difference_engine_v6_12x.py`: second forms of a version, run beside it for contrast.
- `difference_engine_v6_10f.py`, `difference_engine_v6_10g.py`: v6.10 with speed changes only. Their record is equal to v6.10.
- The latest versions are v6.12 and v6.12x. They differ in one rule. See `records/RUN_V6_12_2026-12-09.md`.
- `picture_specimens.py`: 1-bit pictures and the sensor (rows in order, one bit per pixel).
- `pictures_fed_to_v6_10.png`: what seven of the pictures look like.
- `run_all.py`: the runner.
- `time_table.py`: measures which version of one timed job is faster on this machine. It writes `time_table.json`, one table for each hardware signature. That file is made on each machine and is not kept here.
- `records/`: the run records, the prediction file, and one update note.

## How the work is done

- Each version is a copy of the one before it, with its changes listed at the top of the file.
- Every prediction is written before its run. Each run is made once. Nothing is changed after the output is seen.
- Each run record gives: what ran, the measured record, the interpretation, other readings of the same record, and how the predictions came out.
- A failure is a result. It is recorded, not patched.

## Who

Theory and direction: Turtle (GitHub: Dgon164). The code was written with Claude.
