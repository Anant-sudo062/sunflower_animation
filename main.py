#import modules
import numpy as np
import math
from PIL import Image, ImageDraw, ImageFont

#setting canvas dimension
WIDTH = 1080
HEIGHT = 1920

#canvas creation
canvas = Image.new(
    "RGB",
    (WIDTH, HEIGHT),
    (0, 0, 0)
)

#Display and save
canvas.show()
canvas.save("stage1_canvas.png")

print("Canvas created successfully!")
print("Dimensions:", canvas.size)

#object creation
draw = ImageDraw.Draw(canvas)

#characters
characters = ["G", "O", "L", "D", "B", "L", "O", "O", "M"]

#generate random particles
for character in characters:

    x = np.random.randint(0, WIDTH)
    y = np.random.randint(0, HEIGHT)

    draw.text(
        (x, y),
        character,
        fill=(255, 190, 60)
    )

# Display and save
canvas.show()
canvas.save("stage2_particles.png")

print("Random text particles generated!")


#particle arrays
x_positions = np.random.randint(0, WIDTH, 500)
y_positions = np.random.randint(0, HEIGHT, 500)

print("X Positions:", x_positions)
print("Y Positions:", y_positions)
print("Total particles:", len(x_positions))

#new canvas
canvas = Image.new(
    "RGB",
    (WIDTH, HEIGHT),
    (0, 0, 0)
)

draw = ImageDraw.Draw(canvas)

#generate circle
characters = "GOLDEN SUNFLOWER"
center_x = WIDTH // 2
center_y = HEIGHT // 2
radius = 250

#angle generation
angles = np.linspace(
    0,
    2 * math.pi,
    len(characters),
    endpoint=False
)

for i, angle in enumerate(angles):

    x = center_x + radius * math.cos(angle)
    y = center_y + radius * math.sin(angle)

    draw.text(
        (int(x), int(y)),
        characters[i],
        fill=(255, 190, 60)
    )

# Display and save
canvas.show()
canvas.save("stage3_circle.png")

print("Circular particle arrangement created!")

#Flower Creation
canvas = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
draw = ImageDraw.Draw(canvas)

#PARTICLE MOVEMENT

PREVIEW_WIDTH = WIDTH // 2
PREVIEW_HEIGHT = HEIGHT // 2

#Number of particles
particle_count = 100

start_x = np.random.randint(
    0, PREVIEW_WIDTH, particle_count
)

start_y = np.random.randint(
    0, PREVIEW_HEIGHT, particle_count
)

target_x = np.full(
    particle_count, PREVIEW_WIDTH // 2
)

target_y = np.linspace(
    PREVIEW_HEIGHT // 2 - 120,
    PREVIEW_HEIGHT // 2 + 120,
    particle_count
)

#characters
characters = "GOLDENBLOOM"

#font
font = ImageFont.truetype(
    "C:/Windows/Fonts/arial.ttf", 12
)

#Animate frames
frames = []
frame_count = 30

for frame_number in range(frame_count):

    #new frame
    frame = Image.new(
        "RGB",
        (PREVIEW_WIDTH, PREVIEW_HEIGHT),
        (0, 0, 0)
    )

    draw = ImageDraw.Draw(frame)

    t = frame_number / (frame_count - 1)
    progress = t * t * (3 - 2 * t)

    current_x = start_x + progress * (target_x - start_x)
    current_y = start_y + progress * (target_y - start_y)

    #particles
    for i in range(particle_count):

        character = characters[i % len(characters)]

        draw.text(
            (int(current_x[i]), int(current_y[i])),
            character,
            fill=(100, 220, 100),
            font=font,
            anchor="mm"
        )

    frames.append(frame)

#animated frame
frames[0].save(
    "stage4_particle_formation.gif",
    save_all=True,
    append_images=frames[1:],
    duration=60,
    loop=0
)

print("Stage 4: Particle formation animation created!")

import os
os.startfile("stage4_particle_formation.gif")
