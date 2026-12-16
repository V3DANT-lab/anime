"""DRAGON configuration constants.

Jujutsu Kaisen-inspired cursed-energy HUD palette. Colour values are BGR
because OpenCV draws in BGR.
"""

import os

# ---------------------------------------------------------------------------
# Window / camera
# ---------------------------------------------------------------------------
WINDOW_NAME = "DRAGON // CURSED HUD"
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
CAMERA_INDEX = 0
CAMERA_BACKEND = None  # None = auto; set to cv2.CAP_V4L2 on Linux if needed

# ---------------------------------------------------------------------------
# JJK-inspired cursed-energy palette (BGR)
#   Void Black     : #010000 -> (0, 0, 1)
#   Midnight Navy  : #151557 -> (87, 21, 21)
#   Deep Indigo    : #37439E -> (158, 67, 55)
#   Cursed Purple  : #4D196F -> (111, 25, 77)
#   Electric Violet: #806DCF -> (207, 109, 128)
#   Lavender Glow  : #BBB1F0 -> (240, 177, 187)
#   Blood Red      : #7A021F -> (31, 2, 122)
#   Crimson        : #971E59 -> (89, 30, 151)
# ---------------------------------------------------------------------------
COLOR_VOID = (0, 0, 1)
COLOR_NAVY = (87, 21, 21)
COLOR_INDIGO = (158, 67, 55)
COLOR_PURPLE = (111, 25, 77)
COLOR_VIOLET = (207, 109, 128)
COLOR_LAVENDER = (240, 177, 187)
COLOR_BLOOD = (31, 2, 122)
COLOR_CRIMSON = (89, 30, 151)

# Compatibility aliases used by the renderer/HUD.
COLOR_DARK = COLOR_VOID
COLOR_DIM = COLOR_NAVY
COLOR_AMBER = COLOR_INDIGO       # Ten Shadows blue accent
COLOR_WHITE = COLOR_LAVENDER     # highlights / typography
COLOR_RED = COLOR_BLOOD
COLOR_GREEN = COLOR_LAVENDER

# ---------------------------------------------------------------------------
# MediaPipe Hands settings (tuned for low-end CPU)
# ---------------------------------------------------------------------------
MAX_NUM_HANDS = 2
MIN_DETECTION_CONFIDENCE = 0.6
MIN_TRACKING_CONFIDENCE = 0.5
MODEL_COMPLEXITY = 0  # 0 = lite, fastest on CPU

# ---------------------------------------------------------------------------
# Smoothing / temporal filtering
# ---------------------------------------------------------------------------
LANDMARK_SMOOTHING = 0.45   # EMA factor (0..1); higher = smoother but laggier
GESTURE_COOLDOWN = 0.45     # seconds before a new technique can be reported
GESTURE_VOTE_WINDOW = 5     # frames of history used for majority voting
FPS_SMOOTHING = 0.15        # EMA factor for the FPS readout

# ---------------------------------------------------------------------------
# Cursed-energy visual settings
# ---------------------------------------------------------------------------
GLOW_BLUR = 21              # Gaussian kernel size (odd)
GLOW_INTENSITY = 0.9        # blend weight of the glow layer
SKELETON_THICKNESS = 2
JOINT_RADIUS = 4
HUD_FONT = "monospace"      # cv2 font family for the HUD text
HUD_SCALE = 0.45
HUD_THICKNESS = 1

# ---------------------------------------------------------------------------
# File system
# ---------------------------------------------------------------------------
CAPTURE_DIR = "captures"
ASSET_DIR = "assets"
HAND_MODEL_PATH = os.path.join(ASSET_DIR, "hand_landmarker.task")
