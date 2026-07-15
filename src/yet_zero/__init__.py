"""YET Zero — Your Eye Tracker.

A low-budget eye tracking platform based on a cheap USB endoscope camera,
3D-printed parts, and OpenCV image processing.  Uses a simple linear decoder
trained on averaged quadrant brightness from a detected eye region.
"""

from .lib import Calib, Stimulus, StimulusSet, YETI, draw_text, frame_to_surf
from .main import main

__all__ = [
    "Calib",
    "Stimulus",
    "StimulusSet",
    "YETI",
    "draw_text",
    "frame_to_surf",
    "main",
]
