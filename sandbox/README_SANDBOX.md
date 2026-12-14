# The sandbox (first pass, 2026-12-12)

A made board that stands in for the whiteboard, the camera and the car. The engine file is the only code that works on the stream.

## Files

- world.py: the board (200 x 200 cells) and the things on it: ink, blocks, a pointer, a car. The hand's acts. The motor words U, D, L, R, H.
- sensors.py: the camera slot (1 bit for each cell) and the motor slot (the letter of the word). One tick = camera slot, then motor slot.
- loop.py: one tick at a time: the world steps, the hand acts, the sensors take the tick, the engine takes the frames. It writes the run records. It can do a run in pieces.
- session_first.py: the first session (47 ticks). session_first_x.py: the same with a tick of 50 frames.
- session_check.py, session_check_x.py: a small, different board. Used to see that the code runs. Not read for results.
- make_screen.py, screen_template.html: make the page that shows a run.
- SCREEN_first.html, SCREEN_first_x.html: the two runs of the first session. Open in a browser. No network is needed.
- PREDICTION_2026-12-12_sandbox_first.md: written before the runs.
- RUN_SANDBOX_FIRST_2026-12-12.md: the record of the runs.

Every decision in these files is Claude's. Each file lists its decisions at the top.

## To run a session

    cd v6/sandbox
    python3 loop.py ../difference_engine_v6_18s.py session_first.py ../runs/sandbox_first
    python3 make_screen.py ../runs/sandbox_first SCREEN_first.html

The engine file must have step() and finish() (v6.18s or later).
For a long run on a shell that stops after 180 seconds, add `--budget 120` and give the same command again until it ends.

## To make a new session

Copy session_first.py. `setup(world)` puts the things on the board. `ACTS` says what the hand does at which tick:

    ('put', name, kind, row, column, height, width, colour number)
    ('move', name, row, column)
    ('take', name)
    ('cover',)   ('uncover',)
    ('motor', 'R')

## What is not in this pass

- The engine has no output. The motor word comes from the session.
- The hand is a script, not a mouse.
- No microphone slot. No colour for the engine. No soft thing.
