"""
SESSION "first_x" (2026-12-12)

The same board and the same acts as session "first". One thing
differs: the camera slot is 49 frames, not 40. The 9 added frames are
0. One tick is then 50 frames = 51,200 bits = 256 rows of 200 cells.
[Claude's]
"""

from session_first import setup, ACTS, TICKS      # noqa: F401

NAME = 'first_x'
CAMERA_SLOT_FRAMES = 49
