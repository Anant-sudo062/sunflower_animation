import math
import random
import numpy as np
import imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageFont

#Flower ASCII Bouquet

Width = 540
Height = 960
FPS = 30
DURATION = 15
TOTAL_FRAMES = FPS * DURATION
OUTPUT_FILE = "sunflower_bouquet.mp4"

random.seed(12)
np.random.seed(12)

#fonts
FONT_PATH = "ARIAL.TTF"
MESTIKA_PATH = "Mestika.otf"

FONT_SMALL = ImageFont.truetype(FONT_PATH, 7)
FONT_MEDIUM = ImageFont.truetype(FONT_PATH, 9)
FONT_LARGE = ImageFont.truetype(FONT_PATH, 12)

FONT_DECORATIVE = ImageFont.truetype(MESTIKA_PATH, 22)

def smoothstep(value):
    value = max(0.0, min(1.0, value))
    return value * value * (3 - 2 * value)

def make_group(points, color, characters, size=7, start_spread=True):
    """Create a typography-particle group with target and random start positions."""
    points = np.asarray(points, dtype=float)
    if len(points) == 0:
        return None

    starts = np.column_stack((
        np.random.uniform(0, Width, len(points)),
        np.random.uniform(0, Height, len(points))
    )) if start_spread else points.copy()

    return {
        "target": points,
        "start": starts,
        "color": color,
        "chars": characters,
        "font": ImageFont.truetype(FONT_PATH, size),
        "count": len(points)
    }

def line_points(x1, y1, x2, y2, count, jitter=1.5):
    t = np.linspace(0, 1, count)
    x = x1 + (x2 - x1) * t + np.random.normal(0, jitter, count)
    y = y1 + (y2 - y1) * t + np.random.normal(0, jitter, count)
    return np.column_stack((x,y))

def leaf_points(x0, y0, length, angle_deg, count=110, width=19, bend=15):
    """Filled, pointed leaf built from particles."""
    angle = math.radians(angle_deg)
    t = np.random.uniform(0, 1, count)
    side = np. random.uniform(0, 1, count)
    half_width = width * np.sin(np.pi * t)
    across = side * half_width

    #leaf curve
    curve = bend * (t ** 2)
    along_x = length * t
    along_y = curve

    x = x0 + along_x * math.cos(angle) - along_y * math.sin(angle)
    y = y0 + along_x * math.sin(angle) - along_y * math.cos(angle)

    x += -across * math.sin(angle)
    y += across * math.cos(angle)
    return np.column_stack((x, y))

def flower_points(cx, cy, radius, petal_count=15, points_per_petal=42):
    points = []
    for p in range(petal_count):
        angle = 2 * math.pi * p / petal_count
        for _ in range(points_per_petal):
            t = np.random.uniform(0, 1)
            side = np.random.uniform(-1, 1)
            petal_length = radius * np.random.uniform(0.72, 1.0)
            petal_width = radius * 0.22 * math.sin(math.pi *t)
            along = radius * 0.38 + petal_length * t
            across = side * petal_width
            x = cx + along * math.cos(angle) - across * math.sin(angle)
            y = cy + along * math.sin(angle) + across * math.cos(angle)
            points.append((x, y))
    return points

def disk_points(cx, cy, radius, count):
    angle = np.random.uniform(0, 2 * math.pi, count)