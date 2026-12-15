#!/usr/bin/env python3
"""
Shared Toybox Storybook drawing helpers for 2x supersampled (1024x1024 -> 512x512)
wooden-storybook illustrations matching toddler-puzzle's warm Montessori aesthetic:
- Thick warm cocoa-ink (#4A3728) outlines
- Subtle horizontal birch wood-grain texture clipped to shape alpha
- Soft glossy highlights and friendly kawaii eyes/cheeks
"""

import math
from PIL import Image, ImageDraw, ImageFilter, ImageChops

SS = 2
OUT_SIZE = 512
SIZE = OUT_SIZE * SS  # 1024x1024 working canvas
CX, CY = SIZE // 2, SIZE // 2

# Official Toybox Storybook palette + warm toddler-friendly illustration hues
INK = (74, 55, 40, 255)          # #4A3728 Warm Cocoa Ink
INK_SOFT = (122, 98, 80, 255)    # #7A6250
CREAM = (255, 249, 240, 255)     # #FFF9F0
LINEN = (243, 230, 211, 255)     # #F3E6D3
WOOD = (232, 212, 183, 255)      # #E8D4B7
WOOD_BORDER = (201, 169, 126, 255)
CORAL = (232, 111, 92, 255)      # #E86F5C
RED = (218, 66, 56, 255)
RED_DARK = (168, 42, 36, 255)
PINK = (242, 146, 166, 255)
PINK_SOFT = (248, 188, 198, 255)
BLUSH = (244, 152, 138, 195)
ORANGE = (244, 146, 62, 255)
ORANGE_LIGHT = (252, 186, 108, 255)
GOLD = (244, 184, 96, 255)       # #F4B860 Buttercup Gold
YELLOW = (249, 214, 78, 255)
YELLOW_PALE = (254, 240, 168, 255)
MINT = (104, 194, 148, 255)      # #68C294 Meadow Mint
GREEN = (86, 174, 102, 255)
GREEN_DARK = (54, 126, 70, 255)
GREEN_LIGHT = (146, 212, 118, 255)
TEAL = (79, 163, 184, 255)       # #4FA3B8 Sky Teal
BLUE = (96, 168, 224, 255)
BLUE_DARK = (62, 112, 176, 255)
BLUE_LIGHT = (182, 226, 248, 255)
PURPLE = (155, 126, 189, 255)    # #9B7EBD Lavender Plum
PURPLE_LIGHT = (202, 178, 228, 255)
BROWN = (148, 98, 62, 255)
BROWN_LIGHT = (196, 146, 102, 255)
BROWN_DARK = (98, 62, 38, 255)
TAN = (232, 196, 148, 255)
GRAY = (166, 162, 158, 255)
GRAY_LIGHT = (224, 220, 214, 255)
GRAY_DARK = (104, 100, 96, 255)
WHITE = (255, 255, 255, 255)
EYE_DARK = (42, 36, 42, 255)

SW = 16       # Standard thick storybook outline at 1024px -> 8px at 512px
SW_THIN = 10  # Detail outline


def new_canvas():
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def apply_wood_grain(img: Image.Image, strength: int = 16) -> Image.Image:
    """Apply subtle horizontal wooden-toy grain lines clipped to non-transparent pixels."""
    grain = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(grain)
    w, h = img.size
    for y in range(18, h, 26):
        pts = []
        amp = 4.0 + (y % 5) * 1.1
        phase = (y * 0.031) % math.tau
        for x in range(0, w + 32, 32):
            yy = y + math.sin(x * 0.009 + phase) * amp
            pts.append((x, yy))
        col = (255, 248, 232, strength) if (y // 26) % 2 == 0 else (110, 74, 42, int(strength * 0.75))
        gd.line(pts, fill=col, width=4)

    # Mask grain strictly to the existing illustration alpha
    alpha = img.getchannel("A")
    grain_a = grain.getchannel("A")
    masked_a = ImageChops.multiply(grain_a, alpha)
    grain.putalpha(masked_a)
    return Image.alpha_composite(img, grain)


def finalize(img: Image.Image, add_grain: bool = True) -> Image.Image:
    """Apply subtle wood grain and LANCZOS downsample to crisp 512x512 RGBA."""
    if add_grain:
        img = apply_wood_grain(img, strength=18)
    return img.resize((OUT_SIZE, OUT_SIZE), Image.Resampling.LANCZOS)


def ellipse(draw: ImageDraw.ImageDraw, cx, cy, rx, ry, fill, outline=INK, width=SW):
    box = [cx - rx, cy - ry, cx + rx, cy + ry]
    if outline is not None and width > 0:
        draw.ellipse(box, fill=fill, outline=outline, width=width)
    else:
        draw.ellipse(box, fill=fill)


def circle(draw: ImageDraw.ImageDraw, cx, cy, r, fill, outline=INK, width=SW):
    ellipse(draw, cx, cy, r, r, fill, outline=outline, width=width)


def round_rect(draw: ImageDraw.ImageDraw, x0, y0, x1, y1, r, fill, outline=INK, width=SW):
    if outline is not None and width > 0:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill, outline=outline, width=width)
    else:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill)


def poly(draw: ImageDraw.ImageDraw, pts, fill, outline=INK, width=SW):
    pts_f = [(float(x), float(y)) for x, y in pts]
    if fill is not None:
        draw.polygon(pts_f, fill=fill)
    if outline is not None and width > 0:
        closed = pts_f + [pts_f[0]]
        draw.line(closed, fill=outline, width=width, joint="curve")
        for x, y in pts_f:
            r = width * 0.48
            draw.ellipse([x - r, y - r, x + r, y + r], fill=outline)


def smooth_blob(cx, cy, rx, ry, bumps=0, bump_amp=0.0, steps=64, phase=0.0):
    pts = []
    for i in range(steps):
        a = (i / steps) * math.tau
        mod = 1.0 + bump_amp * math.sin(a * bumps + phase) if bumps > 0 else 1.0
        pts.append((cx + math.cos(a) * rx * mod, cy + math.sin(a) * ry * mod))
    return pts


def quad_bezier(p0, p1, p2, steps=24):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1.0 - t
        x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]
        y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    return pts


def cubic_bezier(p0, p1, p2, p3, steps=28):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1.0 - t
        x = (u**3)*p0[0] + 3*(u**2)*t*p1[0] + 3*u*(t**2)*p2[0] + (t**3)*p3[0]
        y = (u**3)*p0[1] + 3*(u**2)*t*p1[1] + 3*u*(t**2)*p2[1] + (t**3)*p3[1]
        pts.append((x, y))
    return pts


def thick_curve(draw: ImageDraw.ImageDraw, pts, color=INK, width=SW):
    if len(pts) < 2:
        return
    draw.line(pts, fill=color, width=width, joint="curve")
    r = width * 0.48
    for p in (pts[0], pts[-1]):
        draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=color)


def draw_star(draw: ImageDraw.ImageDraw, cx, cy, outer_r, inner_r, fill=GOLD, outline=INK, width=SW, points=5, rot=-math.pi/2):
    pts = []
    for i in range(points * 2):
        a = rot + i * math.pi / points
        r = outer_r if i % 2 == 0 else inner_r
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    poly(draw, pts, fill=fill, outline=outline, width=width)


def draw_leaf(draw: ImageDraw.ImageDraw, base_x, base_y, angle_deg, length, width_px, fill=GREEN, outline=INK):
    ang = math.radians(angle_deg)
    ca, sa = math.cos(ang), math.sin(ang)
    nx, ny = -sa, ca
    tip = (base_x + ca * length, base_y + sa * length)
    c1 = (base_x + ca * length * 0.48 + nx * width_px, base_y + sa * length * 0.48 + ny * width_px)
    c2 = (base_x + ca * length * 0.48 - nx * width_px, base_y + sa * length * 0.48 - ny * width_px)
    pts = quad_bezier((base_x, base_y), c1, tip, 18) + quad_bezier(tip, c2, (base_x, base_y), 18)[1:]
    poly(draw, pts, fill=fill, outline=outline, width=SW_THIN)
    mid_tip = (base_x + ca * length * 0.78, base_y + sa * length * 0.78)
    thick_curve(draw, [(base_x + ca * length * 0.14, base_y + sa * length * 0.14), mid_tip], color=GREEN_LIGHT, width=8)


def draw_gloss(draw: ImageDraw.ImageDraw, x, y, rx, ry, angle_deg=-25, alpha=210):
    """Soft cartoon specular highlight pill + dot."""
    ang = math.radians(angle_deg)
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for i in range(28):
        t = (i / 28) * math.tau
        lx = math.cos(t) * rx
        ly = math.sin(t) * ry
        pts.append((x + lx * ca - ly * sa, y + lx * sa + ly * ca))
    draw.polygon(pts, fill=(255, 255, 255, alpha))


def draw_kawaii_face(draw: ImageDraw.ImageDraw, cx, cy, scale=1.0, eye_dx=64, smile_y=28, blush=True, happy_eyes=False):
    """Warm friendly storybook face matching toddler-puzzle's apple_preview.png."""
    ex = eye_dx * scale
    er = 20 * scale
    if happy_eyes:
        for sx in (-1, 1):
            pts = quad_bezier(
                (cx + sx * ex - er, cy + 4 * scale),
                (cx + sx * ex, cy - er * 1.25),
                (cx + sx * ex + er, cy + 4 * scale),
                14
            )
            thick_curve(draw, pts, color=EYE_DARK, width=max(8, int(11 * scale)))
    else:
        for sx in (-1, 1):
            x = cx + sx * ex
            circle(draw, x, cy, er, EYE_DARK, outline=None, width=0)
            circle(draw, x - er * 0.30, cy - er * 0.30, er * 0.34, WHITE, outline=None, width=0)
            circle(draw, x + er * 0.25, cy + er * 0.25, er * 0.15, WHITE, outline=None, width=0)

    if blush:
        bx = ex + 36 * scale
        by = cy + 28 * scale
        for sx in (-1, 1):
            ellipse(draw, cx + sx * bx, by, 26 * scale, 15 * scale, BLUSH, outline=None, width=0)

    # Gentle smile arc
    sm_w = 34 * scale
    sm_y = cy + smile_y * scale
    pts = quad_bezier((cx - sm_w, sm_y - 6 * scale), (cx, sm_y + 28 * scale), (cx + sm_w, sm_y - 6 * scale), 16)
    thick_curve(draw, pts, color=EYE_DARK, width=max(8, int(11 * scale)))


def draw_rotated_ellipse(draw: ImageDraw.ImageDraw, cx, cy, rx, ry, angle_deg, fill, outline=INK, width=SW):
    ang = math.radians(angle_deg)
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for i in range(44):
        t = (i / 44) * math.tau
        lx = math.cos(t) * rx
        ly = math.sin(t) * ry
        pts.append((cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
    poly(draw, pts, fill=fill, outline=outline, width=width)
