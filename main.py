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
    r = radius * np.sqrt(np.random.uniform(0, 1, count))
    return np.column_stack((cx + r * np.cos(angle), cy + r * np.sin(angle)))

groups = []
#stem
stem_specs = [
    (245, 425, 250, 625),
    (265, 420, 260, 630),
    (285, 430, 275, 625),
    (225, 440, 245, 620),
    (305, 445, 280, 620),
    (205, 445, 235, 615),
    (325, 455, 290, 615),
]
stem_points = []
for x1, y1, x2, y2 in stem_specs:
    stem_points.extend(line_points(x1, y1, x2, y2, 65, 2.0))
groups.append(make_group(stem_points, (91, 166, 82), "STEMGREEN", 7))

leaf_specs = [
    (245, 515, 105, 205, 130, 20, -13),
    (260, 545, 115, -18, 135, 21, 17),
    (238, 565, 85, 195, 105, 17, -12),
    (278, 575, 95, -5, 110, 18, 12),
    (225, 590, 75, 210, 95, 16, -9),
    (290, 595, 75, -20, 95, 16, 10),
]
leaf_all = []
for spec in leaf_specs:
    leaf_all.extend(leaf_points(*spec))
groups.append(make_group(leaf_all, (91, 184, 91), "LEAFGREEN", 7))

#sunflower
flower_centres = [
    (125, 300, 54),
    (205, 245, 59),
    (285, 220, 62),
    (370, 265, 58),
    (430, 340, 49),
    (205, 365, 48),
    (330, 365, 50),
]

petals = []
centres = []
for cx, cy, radius in flower_centres:
    petals.extend(flower_points(cx, cy, radius, 16, 55))
    centres.extend(disk_points(cx, cy, radius * 0.39, 220))
groups.append(make_group(petals, (225, 190, 43), "GOLDENBLOOM", 7))
groups.append(make_group(centres, (105, 54, 29), "SUNFLOWER", 7))

#filler flowers
filler_points = []
filler_centres = [
    #between sunflower
    (165, 285),
    (245, 275),
    (330, 255),
    (400, 305),
    (265, 350),
    (150, 390),
    (365, 390),

    #around sunflower
    (105, 245),
    (165, 205),
    (245, 175),
    (330, 175),
    (405, 225),
    (455, 300),
    (420, 385),
    (315, 425),
    (175, 425),
    (90, 340),
]
for fx, fy in filler_centres:
    for petal in range(6):
        angle = 2 * math.pi * petal / 6
        px = fx + 9 * math.cos(angle)
        py = fy + 9 * math.sin(angle)

        petal_points = disk_points(px, py, 3.5, 12)
        filler_points.extend(petal_points)
    filler_points.extend(disk_points(fx, fy, 3, 12))

groups.append(make_group(filler_points, (245, 240, 220), "PETAL", 7))


#wrapper
wrap_points = []

for _ in range(4500):
    t = np.random.uniform(0, 1)
    side = np.random.uniform(-1, 1)

    y = 435 + t * 280
    half_width = 145 - 95 * t
    x = 270 + side * half_width + 12 * t
    wrap_points.append((x, y))

wrapper_group = make_group(
    wrap_points,
    (222, 177, 125),
    "PAPERKRAFT",
    8
)
wrapper_group["start"] = (
    wrapper_group["target"]
    + np.random.normal(
        0, 5,
        wrapper_group["target"].shape
    )
)
groups.append(wrapper_group)

fold_points = []
fold_points.extend(line_points(165, 445, 210, 665, 100, 1.5))
fold_points.extend(line_points(375, 445, 330, 665, 100, 1.5))
fold_points.extend(line_points(270, 465, 270, 700, 100, 1.5))

groups.append(make_group(fold_points, (225, 174, 119), "KRAFT", 8))
#ribbon
bow_points = []
for sign in [-1, 1]:

    t = np.linspace(0, 2 * math.pi, 200)

    x = 270 + sign * (
        28 * np.cos(t)
    )

    y = 565 + 15 * np.sin(t) * (
        0.8 + 0.2 * np.cos(t)
    )

    bow_points.extend(
        np.column_stack((x, y))
    )
bow_points.extend(
    disk_points(270, 565, 10, 140)
)

for sign in [-1, 1]:

    t = np.linspace(0, 1, 150)
    x = (
        270
        + sign * (8 + 38 * t)
        + sign * 8 * np.sin(np.pi * t)
    )
    y = 572 + 90 * t
    bow_points.extend(
        np.column_stack((x, y))
    )

ribbon_group = make_group(
    bow_points,
    (218, 157, 65),
    "GOLDRIBBON",
    9
)
ribbon_group["start"] = (
    ribbon_group["target"]
    + np.random.normal(
        0, 2,
        ribbon_group["target"].shape
    )
)
groups.append(ribbon_group)

#animation
def group_progress(frame_number, start_seconds, end_seconds):
    seconds = frame_number / FPS
    return smoothstep((seconds - start_seconds) / (end_seconds - start_seconds))

def draw_particles(draw, group, progress, frame_number):
    if group is None:
        return

    positions = group["start"] + progress * (group["target"] - group["start"])

    seconds = frame_number / FPS
    drift = math.sin(seconds * 1.5) * 1.0

    for i, (x, y) in enumerate(positions):
        if x < -10 or x > Width + 10 or y < -10 or y > Height + 10:
            continue
        char = group["chars"][i % len(group["chars"])]
        draw.text(
            (int(x), int(y + drift)),
            char,
            fill=group["color"],
            font=group["font"],
            anchor="mm"
        )

#butterfly
def draw_butterfly(draw, x, y, flap):
    wing = 12 + 4 * math.sin(flap)
    teal = (54, 190, 184)

    draw.ellipse((x - wing - 8, y - 8, x - 2, y + 8), fill=teal)
    draw.ellipse((x + 2, y - 8, x + wing + 8, y + 8), fill=teal)
    draw.line((x, y - 8, x, y + 10), fill=(225, 220, 180), width=2)
    draw.arc((x - 8, y - 18, x, y - 5), 180, 280, fill=teal, width=1)
    draw.arc((x, y - 18, x + 8, y - 5), 260, 360, fill=teal, width=1)

def draw_background_words(draw, frame_number):
    words = ["GOLDEN", "BLOOM", "ARYA", "SUNSHINE", "FLOWER", "LOVE", "YOU"]
    for i, word in enumerate(words):
        x = (i * 103 + 35) % Width
        y = (i * 137 + frame_number * 0.55) % 620
        draw.text((x, y), word, fill=(55, 43, 27), font=FONT_SMALL)

def draw_scrolling_code(draw, frame_number):
    lines = [
        "import numpy as np",
        "for petal in sunflower:",
        "   bloom(golden_light)",
        "leaf.grow(direction)",
        "particles.form_bouquet()",
        "while flowers : keep_growing()",
        "render(frame, 30_fps)",
        "return golden_bloom"
    ]
    draw.text((24, 660), "A LITTLE BIT OF CODE, A LOT OF BLOOM", fill=(160, 122, 69), font=FONT_MEDIUM)
    offset = (frame_number * 1.4) % 190
    for i, line in enumerate(lines):
        y = 700 + i * 27 - offset
        if 690 <= y <= 950:
            draw.text((35 + (i % 3) * 9, y), line, fill=(74, 105, 76), font=FONT_MEDIUM)

timings = [
    (0.8, 3.6),
    (2.0, 5.0),
    (4.0, 8.0),
    (5.0, 8.5),
    (6.0, 9.0),
    (7.0, 10.0),
    (9.0, 11.0),
    (10.0, 12.0),
]

print("Rendering sunflower bouquet...")
print("This may take a few minutes. Please keep the terminal open.")

writer = imageio.get_writer(
    OUTPUT_FILE,
    fps=FPS,
    codec="libx264",
    quality=8,
    macro_block_size=16
)

try:
    for frame_number in range(TOTAL_FRAMES):
        frame = Image.new("RGB", (Width, Height), (0, 0, 0))
        draw = ImageDraw.Draw(frame)

        draw_background_words(draw, frame_number)
        for index in [0, 1]:
            group = groups[index]
            timing = timings[index]

            progress = group_progress(frame_number, timing[0], timing[1])
            draw_particles(draw, group, progress, frame_number)

        draw.polygon(
            [
                (125, 415),
                (415, 415),
                (365, 650),
                (300, 730),
                (240, 730),
                (175, 650)
            ],
            fill=(116, 77, 48)
        )
        draw.polygon(
            [
                (125, 415),
                (220, 465),
                (235, 650),
                (190, 635),
                (150, 535)
            ],
            fill=(151, 103, 65)
        )
        draw.polygon(
            [
                (415, 415),
                (320, 465),
                (305, 650),
                (350, 635),
                (390, 535)
            ],
            fill=(139, 91, 55)
        )
        draw.polygon(
            [
                (165, 445),
                (375, 445),
                (330, 665),
                (270, 715),
                (210, 665)
            ],
            fill=(183, 132, 86)
        )
        draw.line(
            [(165, 445), (210, 665), (270, 715)],
            fill=(213, 168, 117),
            width=2
        )
        draw.line(
            [(375, 445), (330, 665), (270, 715)],
            fill=(225, 180, 128),
            width=2
        )

        render_order = [5, 2, 3, 4, 6, 7]
        for index in render_order:
            group = groups[index]
            timing = timings[index]

            progress = group_progress(frame_number, timing[0], timing[1])
            draw_particles(draw, group, progress, frame_number)

        #butterfly moves around bouquet
        seconds = frame_number / FPS
        butterfly_x = 270 + 175 * math.sin(seconds * 0.75)
        butterfly_y = 270 + 115 * math.cos(seconds * 0.9)
        if seconds > 1.0:
            draw_butterfly(draw, int(butterfly_x), int(butterfly_y), seconds * 12)

        for i in range(45):
            px = (i * 83 + frame_number * (0.35 + (i % 3) * 0.1)) % Width
            py = (i * 47 + frame_number * 0.22) % 630
            draw.point((int(px), int(py)), fill=(116, 83, 38))

        draw_scrolling_code(draw, frame_number)

        frame = frame.resize((1080, 1920), Image.Resampling.LANCZOS)
        writer.append_data(np.asarray(frame))

        if (frame_number + 1) % 30 == 0:
            print(f"Rendered {frame_number + 1}/{TOTAL_FRAMES} frames")

finally:
    writer.close()

print(f"Finished! Video saved as: {OUTPUT_FILE}")