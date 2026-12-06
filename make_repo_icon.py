"""Generates CydiaIcon.png for the Chaos repo: a bold chaotic burst/swirl,
flat design, legible at small Cydia list-row sizes."""

import math
import random
from PIL import Image, ImageDraw, ImageFilter

random.seed(3)
SIZE = 128


def make_icon():
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    radius = int(SIZE * 0.47)
    mask = Image.new("L", (SIZE, SIZE), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=int(SIZE * 0.22), fill=255)

    bg = Image.new("RGB", (SIZE, SIZE))
    bdraw = ImageDraw.Draw(bg)
    top = (0x1A, 0x0A, 0x0A)
    bottom = (0x05, 0x02, 0x02)
    for y in range(SIZE):
        t = y / SIZE
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        bdraw.line([(0, y), (SIZE, y)], fill=col)
    bg.putalpha(mask)
    img.alpha_composite(bg)

    cx, cy = SIZE / 2, SIZE / 2

    # Chaotic jagged burst rays, alternating red/orange.
    n_rays = 9
    for i in range(n_rays):
        angle = (2 * math.pi / n_rays) * i + random.uniform(-0.12, 0.12)
        length = radius * random.uniform(0.75, 1.0)
        width = SIZE * random.uniform(0.035, 0.07)
        x2 = cx + length * math.cos(angle)
        y2 = cy + length * math.sin(angle)
        color = (255, 80, 20, 235) if i % 2 == 0 else (255, 180, 30, 220)
        draw.line([(cx, cy), (x2, y2)], fill=color, width=max(2, int(width)))

    glow = img.filter(ImageFilter.GaussianBlur(SIZE * 0.015))
    img = Image.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 0)), glow)
    draw = ImageDraw.Draw(img)

    # Bright jagged core (lightning-bolt-ish chaos symbol).
    core_pts = [
        (cx - SIZE * 0.05, cy - SIZE * 0.26),
        (cx + SIZE * 0.14, cy - SIZE * 0.26),
        (cx - SIZE * 0.02, cy + SIZE * 0.02),
        (cx + SIZE * 0.12, cy + SIZE * 0.02),
        (cx - SIZE * 0.10, cy + SIZE * 0.28),
        (cx - SIZE * 0.02, cy + SIZE * 0.0),
        (cx - SIZE * 0.17, cy + SIZE * 0.0),
    ]
    draw.polygon(core_pts, fill=(255, 255, 255, 255))

    mask2 = Image.new("L", (SIZE, SIZE), 0)
    m2draw = ImageDraw.Draw(mask2)
    m2draw.rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=int(SIZE * 0.22), fill=255)
    img.putalpha(ImageOpMin(img.split()[3], mask2))

    img.save("CydiaIcon.png")
    print("wrote CydiaIcon.png", img.size)


def ImageOpMin(a, b):
    from PIL import ImageChops
    return ImageChops.darker(a, b)


if __name__ == "__main__":
    make_icon()
