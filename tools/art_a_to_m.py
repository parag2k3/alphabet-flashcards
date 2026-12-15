#!/usr/bin/env python3
"""Hand-crafted wooden-storybook illustrations for letters A through M (39 cards)."""

import math
from PIL import Image, ImageDraw, ImageChops
from art_helpers import (
    CX, CY, SIZE, SW, SW_THIN,
    INK, CREAM, LINEN, WOOD, CORAL, RED, RED_DARK, PINK, PINK_SOFT, BLUSH,
    ORANGE, ORANGE_LIGHT, GOLD, YELLOW, YELLOW_PALE, MINT, GREEN, GREEN_DARK,
    GREEN_LIGHT, TEAL, BLUE, BLUE_DARK, BLUE_LIGHT, PURPLE, PURPLE_LIGHT,
    BROWN, BROWN_LIGHT, BROWN_DARK, TAN, GRAY, GRAY_LIGHT, GRAY_DARK, WHITE, EYE_DARK,
    new_canvas, finalize, ellipse, circle, round_rect, poly, smooth_blob,
    quad_bezier, cubic_bezier, thick_curve, draw_star, draw_leaf,
    draw_gloss, draw_kawaii_face, draw_rotated_ellipse,
)


# =============================================================================
# A: Apple, Alligator, Airplane
# =============================================================================

def draw_a_apple():
    img, d = new_canvas()
    # Stem seated solidly inside the top apple cleft
    poly(d, [(492, 390), (478, 178), (524, 172), (534, 390)], BROWN)
    # Leaf sprouting from stem
    draw_leaf(d, 524, 272, -32, 220, 78, GREEN)
    # Lush classic plump apple silhouette (top ~y=310, bottom ~y=845)
    pts = []
    for i in range(96):
        t = (i / 96) * math.tau
        s = math.sin(t)
        c = math.cos(t)
        # Wide rounded upper lobes tapering gently to soft dual-lobe base
        r_x = 302.0 * (1.0 + 0.08 * c - 0.06 * math.cos(2.0 * t))
        x = s * r_x
        y = -c * 265.0
        # Gentle top & bottom cleft dimples
        cleft = math.exp(-((abs(s)) / 0.28) ** 2)
        if c > 0:
            y += cleft * 54.0
        else:
            y -= cleft * 28.0
        pts.append((CX + x, 588.0 + y))
    poly(d, pts, RED)
    # Soft top dimple arc right under stem base
    thick_curve(d, quad_bezier((458, 378), (512, 404), (566, 378), 16), RED_DARK, 12)
    draw_gloss(d, 326, 466, 26, 76, angle_deg=18)
    circle(d, 304, 566, 15, (255, 255, 255, 210), outline=None)
    draw_kawaii_face(d, CX, 598, scale=1.08, eye_dx=72, smile_y=36)
    return finalize(img)


def draw_a_alligator():
    img, d = new_canvas()
    # Curled tail behind
    tail = quad_bezier((690, 620), (885, 650), (840, 445), 24) + quad_bezier((840, 445), (810, 565), (670, 535), 24)
    poly(d, tail, GREEN)
    # Back ridges
    for rx, ry in [(745, 515), (785, 490), (650, 495), (575, 465)]:
        poly(d, [(rx - 22, ry + 26), (rx, ry - 18), (rx + 22, ry + 26)], GREEN_DARK, width=10)
    # Plump body
    ellipse(d, 540, 600, 220, 145, GREEN)
    ellipse(d, 520, 665, 165, 72, YELLOW_PALE, outline=None)
    for sx in (425, 485, 545, 605):
        thick_curve(d, [(sx, 620), (sx, 718)], GOLD, 8)
    # Legs
    round_rect(d, 370, 685, 452, 778, 34, GREEN)
    round_rect(d, 610, 685, 692, 778, 34, GREEN)
    # Snout + head
    round_rect(d, 160, 445, 460, 588, 64, GREEN)
    ellipse(d, 445, 448, 122, 108, GREEN)
    # Cute white teeth along smile
    for tx in (210, 260, 310, 360):
        poly(d, [(tx - 15, 548), (tx, 580), (tx + 15, 548)], WHITE, width=8)
    # Smile line
    thick_curve(d, quad_bezier((178, 536), (315, 566), (435, 532), 20), INK, 12)
    # Nostrils
    circle(d, 212, 474, 12, GREEN_DARK, outline=None)
    circle(d, 250, 474, 12, GREEN_DARK, outline=None)
    # Friendly protruding eyes on top
    for ex in (418, 492):
        circle(d, ex, 368, 48, GREEN)
        circle(d, ex, 368, 30, WHITE, width=10)
        circle(d, ex - 4, 368, 16, EYE_DARK, outline=None)
        circle(d, ex - 10, 360, 6, WHITE, outline=None)
    ellipse(d, 385, 485, 24, 14, BLUSH, outline=None)
    return finalize(img)


def draw_a_airplane():
    img, d = new_canvas()
    # Far wing
    poly(d, [(480, 440), (630, 265), (705, 290), (595, 455)], CORAL)
    # Tail fin
    poly(d, [(195, 485), (145, 310), (240, 315), (320, 465)], CORAL)
    # Main fuselage
    ellipse(d, 515, 520, 330, 118, BLUE)
    # Stripe
    round_rect(d, 210, 518, 825, 558, 18, CREAM, outline=None)
    # Nose cone
    ellipse(d, 820, 520, 48, 72, GOLD)
    # Propeller
    ellipse(d, 872, 435, 22, 92, CORAL)
    ellipse(d, 872, 605, 22, 92, CORAL)
    circle(d, 868, 520, 30, RED)
    # Cockpit & windows
    ellipse(d, 685, 465, 76, 48, BLUE_LIGHT)
    for wx in (410, 500, 590):
        circle(d, wx, 482, 32, BLUE_LIGHT, width=12)
        draw_gloss(d, wx - 8, 472, 10, 6, -30)
    # Near wing
    poly(d, [(430, 558), (620, 558), (475, 765), (370, 735)], GOLD)
    # Cute smile on nose
    thick_curve(d, quad_bezier((742, 574), (776, 598), (804, 574), 14), INK, 10)
    return finalize(img)


# =============================================================================
# B: Banana, Bear, Ball
# =============================================================================

def draw_b_banana():
    img, d = new_canvas()
    # Plump curved crescent banana
    outer = cubic_bezier((255, 240), (195, 595), (435, 845), (810, 720), 36)
    inner = cubic_bezier((810, 720), (575, 650), (425, 485), (375, 235), 36)
    pts = outer + inner[1:]
    poly(d, pts, YELLOW)
    # Inner highlight curve
    hl = cubic_bezier((295, 340), (285, 580), (470, 745), (725, 695), 24)
    thick_curve(d, hl, YELLOW_PALE, 22)
    # Stem top & brown tip
    poly(d, [(255, 240), (285, 168), (355, 178), (375, 235)], BROWN)
    circle(d, 808, 718, 22, BROWN_DARK)
    # Kawaii face on curve
    draw_kawaii_face(d, 465, 575, scale=0.95, eye_dx=58, smile_y=32)
    return finalize(img)


def draw_b_bear():
    img, d = new_canvas()
    # Ears
    for ex in (305, 719):
        circle(d, ex, 282, 92, BROWN)
        circle(d, ex, 282, 50, TAN, outline=None)
    # Body
    ellipse(d, CX, 705, 210, 175, BROWN)
    ellipse(d, CX, 725, 125, 110, TAN, outline=None)
    # Paws
    ellipse(d, 315, 665, 72, 52, BROWN)
    ellipse(d, 709, 665, 72, 52, BROWN)
    # Head
    ellipse(d, CX, 455, 245, 215, BROWN)
    # Muzzle
    ellipse(d, CX, 515, 98, 76, TAN, width=10)
    # Nose
    ellipse(d, CX, 482, 38, 26, BROWN_DARK, outline=None)
    draw_gloss(d, CX - 10, 474, 12, 6, -15)
    # Eyes & blush
    for sx in (-1, 1):
        circle(d, CX + sx * 88, 422, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 88 - 6, 415, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 132, 472, 32, 18, BLUSH, outline=None)
    # Smile
    thick_curve(d, [(CX, 506), (CX, 535)], INK, 10)
    thick_curve(d, quad_bezier((CX - 42, 534), (CX - 20, 560), (CX, 534), 12), INK, 10)
    thick_curve(d, quad_bezier((CX, 534), (CX + 20, 560), (CX + 42, 534), 12), INK, 10)
    return finalize(img)


def draw_b_ball():
    img, d = new_canvas()
    r = 325
    # Beach ball panels drawn on separate clipped layer
    ball = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    bd = ImageDraw.Draw(ball)
    circle(bd, CX, CY, r, CREAM, outline=None)
    # Colored curved stripes
    bd.pieslice([CX - r, CY - r, CX + r, CY + r], -30, 30, fill=CORAL)
    bd.pieslice([CX - r, CY - r, CX + r, CY + r], 30, 90, fill=CREAM)
    bd.pieslice([CX - r, CY - r, CX + r, CY + r], 90, 150, fill=TEAL)
    bd.pieslice([CX - r, CY - r, CX + r, CY + r], 150, 210, fill=CREAM)
    bd.pieslice([CX - r, CY - r, CX + r, CY + r], 210, 270, fill=GOLD)
    bd.pieslice([CX - r, CY - r, CX + r, CY + r], 270, 330, fill=MINT)
    # Panel seam lines
    for deg in range(-30, 330, 60):
        a = math.radians(deg)
        thick_curve(bd, [(CX, CY), (CX + math.cos(a) * r, CY + math.sin(a) * r)], INK, 12)
    circle(bd, CX, CY, 62, CREAM, width=12)
    circle(bd, CX, CY, 34, RED, width=10)
    # Outer rim
    circle(bd, CX, CY, r, None, outline=INK, width=SW)
    draw_gloss(bd, CX - 135, CY - 140, 42, 95, angle_deg=34, alpha=190)
    img = Image.alpha_composite(img, ball)
    return finalize(img)


# =============================================================================
# C: Cookie, Cat, Car
# =============================================================================

def draw_c_cookie():
    img, d = new_canvas()
    pts = smooth_blob(CX, CY, 318, 312, bumps=10, bump_amp=0.035, steps=80)
    poly(d, pts, TAN)
    # Soft warm baked rim
    inner = smooth_blob(CX, CY, 275, 270, bumps=8, bump_amp=0.03, steps=64)
    poly(d, inner, (240, 206, 154, 255), outline=None)
    # Chocolate chips
    chips = [
        (370, 355, 36), (625, 345, 34), (505, 290, 30),
        (315, 535, 32), (695, 505, 38), (370, 695, 34),
        (615, 690, 36), (510, 742, 28),
    ]
    for cx, cy, cr in chips:
        cpts = smooth_blob(cx, cy, cr, cr * 0.85, bumps=5, bump_amp=0.1, steps=24, phase=cx)
        poly(d, cpts, BROWN_DARK, width=8)
        draw_gloss(d, cx - cr * 0.25, cy - cr * 0.25, cr * 0.25, cr * 0.16, -20, 140)
    draw_kawaii_face(d, CX, 520, scale=1.08, eye_dx=72, smile_y=36)
    return finalize(img)


def draw_c_cat():
    img, d = new_canvas()
    # Curled tail
    tail = cubic_bezier((675, 730), (880, 740), (890, 495), (775, 490), 28)
    thick_curve(d, tail, ORANGE, 58)
    thick_curve(d, tail, INK, 74)
    thick_curve(d, tail, ORANGE, 44)
    # Body
    ellipse(d, 500, 695, 195, 165, ORANGE)
    ellipse(d, 500, 720, 110, 105, CREAM, outline=None)
    # Paws
    ellipse(d, 410, 825, 58, 40, CREAM)
    ellipse(d, 590, 825, 58, 40, CREAM)
    # Pointy ears
    poly(d, [(320, 395), (305, 200), (455, 295)], ORANGE)
    poly(d, [(345, 360), (336, 250), (422, 308)], PINK_SOFT, outline=None)
    poly(d, [(680, 395), (695, 200), (545, 295)], ORANGE)
    poly(d, [(655, 360), (664, 250), (578, 308)], PINK_SOFT, outline=None)
    # Head
    ellipse(d, 500, 435, 225, 185, ORANGE)
    # Forehead tabby stripes
    for sx in (-46, 0, 46):
        round_rect(d, 500 + sx - 12, 268, 500 + sx + 12, 336, 10, CORAL, outline=None)
    # Whiskers
    for wy, dy in [(462, -16), (488, 0), (514, 16)]:
        thick_curve(d, [(228, wy + dy), (355, wy)], INK, 10)
        thick_curve(d, [(645, wy), (772, wy + dy)], INK, 10)
    # Eyes, pink triangle nose, cute cat mouth
    for sx in (-1, 1):
        circle(d, 500 + sx * 82, 422, 22, EYE_DARK, outline=None)
        circle(d, 500 + sx * 82 - 6, 415, 7, WHITE, outline=None)
        ellipse(d, 500 + sx * 124, 464, 28, 16, BLUSH, outline=None)
    poly(d, [(480, 464), (520, 464), (500, 488)], PINK, width=8)
    thick_curve(d, quad_bezier((458, 496), (479, 524), (500, 492), 12), INK, 10)
    thick_curve(d, quad_bezier((500, 492), (521, 524), (542, 496), 12), INK, 10)
    return finalize(img)


def draw_c_car():
    img, d = new_canvas()
    # Top cabin
    poly(d, [(275, 515), (355, 325), (655, 325), (750, 515)], CORAL)
    # Windows
    poly(d, [(328, 495), (382, 365), (500, 365), (500, 495)], BLUE_LIGHT, width=12)
    poly(d, [(524, 495), (524, 365), (632, 365), (702, 495)], BLUE_LIGHT, width=12)
    # Car body
    round_rect(d, 145, 495, 880, 685, 68, CORAL)
    # Headlight & taillight
    ellipse(d, 855, 575, 34, 42, YELLOW)
    ellipse(d, 165, 575, 24, 38, GOLD)
    # Bumpers
    round_rect(d, 125, 635, 220, 680, 20, GRAY_LIGHT, width=12)
    round_rect(d, 805, 635, 900, 680, 20, GRAY_LIGHT, width=12)
    # Wheels
    for wx in (320, 705):
        circle(d, wx, 695, 96, GRAY_DARK)
        circle(d, wx, 695, 52, CREAM, width=12)
        circle(d, wx, 695, 22, GOLD, width=8)
    # Cute smile on side
    thick_curve(d, quad_bezier((475, 585), (512, 616), (549, 585), 14), INK, 10)
    return finalize(img)


# =============================================================================
# D: Donut, Dog, Drum
# =============================================================================

def draw_d_donut():
    img, d = new_canvas()
    # Dough base
    circle(d, CX, CY, 330, TAN)
    # Wavy pink frosting
    frost = smooth_blob(CX, CY, 298, 294, bumps=9, bump_amp=0.065, steps=84)
    poly(d, frost, PINK)
    # Center hole cut out cleanly (paint transparent then draw outline!)
    mask = Image.new("L", (SIZE, SIZE), 255)
    md = ImageDraw.Draw(mask)
    md.ellipse([CX - 102, CY - 102, CX + 102, CY + 102], fill=0)
    img.putalpha(ImageChops.multiply(img.getchannel("A"), mask))
    d = ImageDraw.Draw(img)
    circle(d, CX, CY, 102, None, outline=INK, width=SW)
    # Colorful sprinkles
    sprinkles = [
        (360, 325, 25, YELLOW), (520, 265, -18, TEAL), (675, 340, 42, MINT),
        (735, 495, -35, GOLD), (690, 665, 22, WHITE), (520, 745, 10, CORAL),
        (340, 680, -40, TEAL), (285, 515, 35, YELLOW), (430, 320, -25, WHITE),
        (615, 710, -15, YELLOW),
    ]
    for sx, sy, ang, col in sprinkles:
        draw_rotated_ellipse(d, sx, sy, 28, 12, ang, col, outline=INK, width=7)
    draw_gloss(d, 355, 395, 22, 58, 35, 180)
    return finalize(img)


def draw_d_dog():
    img, d = new_canvas()
    # Wagging tail
    tail = quad_bezier((695, 675), (845, 630), (855, 515), 20)
    thick_curve(d, tail, INK, 64)
    thick_curve(d, tail, GOLD, 36)
    # Body
    ellipse(d, 512, 700, 195, 155, GOLD)
    # Collar
    round_rect(d, 385, 558, 639, 612, 24, CORAL)
    circle(d, CX, 616, 26, YELLOW, width=10)
    # Paws
    ellipse(d, 415, 825, 62, 42, CREAM)
    ellipse(d, 609, 825, 62, 42, CREAM)
    # Floppy ears
    draw_rotated_ellipse(d, 275, 445, 76, 155, 18, BROWN)
    draw_rotated_ellipse(d, 749, 445, 76, 155, -18, BROWN)
    # Head
    ellipse(d, CX, 425, 215, 185, GOLD)
    # Cute brown patch over one eye
    ellipse(d, 430, 395, 74, 68, BROWN, outline=None)
    # Muzzle
    ellipse(d, CX, 495, 96, 72, CREAM, width=10)
    # Happy pink tongue
    ellipse(d, CX, 555, 32, 38, PINK, width=10)
    # Nose
    ellipse(d, CX, 466, 38, 26, BROWN_DARK, outline=None)
    draw_gloss(d, CX - 10, 458, 12, 6, -15)
    # Eyes
    for sx in (-1, 1):
        circle(d, CX + sx * 80, 398, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 80 - 6, 391, 7, WHITE, outline=None)
    thick_curve(d, quad_bezier((CX - 46, 512), (CX - 22, 540), (CX, 510), 12), INK, 10)
    thick_curve(d, quad_bezier((CX, 510), (CX + 22, 540), (CX + 46, 512), 12), INK, 10)
    return finalize(img)


def draw_d_drum():
    img, d = new_canvas()
    # Drum cylinder body
    poly(d, [(220, 420), (804, 420), (775, 740), (249, 740)], CORAL)
    ellipse(d, CX, 740, 263, 72, RED_DARK)
    # Zigzag golden stripe around drum
    zz = [(228, 490), (315, 695), (415, 490), (512, 695), (610, 490), (710, 695), (796, 490)]
    thick_curve(d, zz, GOLD, 24)
    # Wooden rims
    ellipse(d, CX, 740, 266, 72, None, outline=INK, width=SW)
    ellipse(d, CX, 425, 292, 86, TEAL)
    ellipse(d, CX, 420, 272, 74, CREAM, width=12)
    # Two drumsticks on top
    thick_curve(d, [(280, 200), (485, 395)], BROWN_LIGHT, 26)
    thick_curve(d, [(280, 200), (485, 395)], INK, 34)
    thick_curve(d, [(280, 200), (485, 395)], BROWN_LIGHT, 16)
    circle(d, 490, 400, 32, GOLD)
    thick_curve(d, [(744, 200), (550, 395)], INK, 34)
    thick_curve(d, [(744, 200), (550, 395)], BROWN_LIGHT, 16)
    circle(d, 546, 400, 32, GOLD)
    return finalize(img)


# =============================================================================
# E: Egg, Elephant, Excavator
# =============================================================================

def draw_e_egg():
    img, d = new_canvas()
    # Classic oval egg (narrower on top)
    pts = []
    for i in range(84):
        t = (i / 84) * math.tau
        ry = 345
        y = math.sin(t) * ry
        rx = 265 * (1.0 + 0.16 * math.sin(t))
        x = math.cos(t) * rx
        pts.append((CX + x, CY + 25 + y))
    poly(d, pts, CREAM)
    # Subtle warm speckled dots
    for dx, dy, dr in [(365, 340, 14), (635, 380, 16), (670, 620, 12), (350, 660, 15)]:
        circle(d, dx, dy, dr, WOOD, outline=None)
    draw_gloss(d, 388, 378, 26, 78, 22, 220)
    draw_kawaii_face(d, CX, 555, scale=1.1, eye_dx=72, smile_y=36)
    return finalize(img)


def draw_e_elephant():
    img, d = new_canvas()
    # Big floppy ears
    ellipse(d, 258, 455, 142, 185, BLUE)
    ellipse(d, 268, 470, 90, 128, PINK_SOFT, outline=None)
    ellipse(d, 766, 455, 142, 185, BLUE)
    ellipse(d, 756, 470, 90, 128, PINK_SOFT, outline=None)
    # Body & feet
    ellipse(d, CX, 685, 225, 165, BLUE)
    round_rect(d, 330, 745, 445, 860, 42, BLUE)
    round_rect(d, 579, 745, 694, 860, 42, BLUE)
    for tx in (356, 388, 420, 605, 637, 669):
        circle(d, tx, 845, 14, CREAM, width=6)
    # Head
    ellipse(d, CX, 440, 215, 195, BLUE)
    # Curled trunk
    trunk = cubic_bezier((512, 485), (512, 650), (645, 685), (675, 595), 24)
    thick_curve(d, trunk, INK, 92)
    thick_curve(d, trunk, BLUE, 64)
    circle(d, 675, 592, 30, BLUE, width=12)
    # Eyes & blush
    for sx in (-1, 1):
        circle(d, CX + sx * 86, 415, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 86 - 6, 408, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 128, 462, 28, 16, BLUSH, outline=None)
    return finalize(img)


def draw_e_excavator():
    img, d = new_canvas()
    # Track base
    round_rect(d, 185, 660, 655, 795, 66, GRAY_DARK)
    for wx in (260, 365, 470, 575):
        circle(d, wx, 728, 44, GRAY_LIGHT, width=10)
        circle(d, wx, 728, 18, GOLD, outline=None)
    # Boom arm
    poly(d, [(510, 480), (670, 250), (735, 290), (575, 535)], GOLD)
    poly(d, [(665, 265), (825, 455), (775, 495), (630, 310)], GOLD)
    # Scoop bucket
    poly(d, [(745, 480), (885, 465), (900, 605), (755, 625), (710, 560)], GRAY)
    for ty in (568, 592, 612):
        poly(d, [(715, ty), (675, ty + 8), (715, ty + 16)], GRAY_DARK, width=6)
    # Cab body
    round_rect(d, 210, 495, 590, 665, 36, YELLOW)
    round_rect(d, 320, 325, 560, 515, 32, YELLOW)
    # Cab window
    round_rect(d, 355, 358, 525, 490, 22, BLUE_LIGHT, width=12)
    # Warning beacon
    round_rect(d, 405, 275, 475, 330, 18, CORAL, width=12)
    # Stripes on body
    for sx in (245, 295):
        round_rect(d, sx, 540, sx + 22, 625, 8, GRAY_DARK, outline=None)
    return finalize(img)


# =============================================================================
# F: Fries, Frog, Fire Truck
# =============================================================================

def draw_f_fries():
    img, d = new_canvas()
    # Golden fries poking out in a fan
    fries_specs = [
        (330, 250, -14), (390, 210, -8), (455, 190, -3),
        (520, 185, 2), (585, 200, 7), (645, 225, 12), (695, 265, 17),
        (360, 275, -10), (490, 235, 0), (615, 255, 10),
    ]
    for fx, fy, ang in fries_specs:
        # Rotated rounded fry bar
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        hw, hh = 34, 185
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        pts = [(fx + x * ca - y * sa, fy + 160 + x * sa + y * ca) for x, y in corners]
        poly(d, pts, YELLOW)
    # Classic red fry carton
    carton = [
        (275, 430), (355, 475), (512, 492), (669, 475), (749, 430),
        (690, 825), (334, 825)
    ]
    poly(d, carton, RED)
    # Yellow arch emblem on front
    draw_kawaii_face(d, CX, 645, scale=1.02, eye_dx=68, smile_y=32)
    return finalize(img)


def draw_f_frog():
    img, d = new_canvas()
    # Lily pad beneath
    ellipse(d, CX, 775, 345, 92, GREEN_LIGHT)
    poly(d, [(CX, 775), (795, 735), (845, 795)], (0, 0, 0, 0), outline=None)
    # Hind legs
    ellipse(d, 310, 695, 105, 82, GREEN)
    ellipse(d, 714, 695, 105, 82, GREEN)
    # Body
    ellipse(d, CX, 640, 215, 155, GREEN)
    ellipse(d, CX, 675, 145, 95, YELLOW_PALE, outline=None)
    # Front feet
    ellipse(d, 410, 765, 58, 34, GREEN)
    ellipse(d, 614, 765, 58, 34, GREEN)
    # Head
    ellipse(d, CX, 465, 225, 155, GREEN)
    # Big cute frog eyes on top
    for ex in (385, 639):
        circle(d, ex, 325, 82, GREEN)
        circle(d, ex, 325, 54, WHITE, width=10)
        circle(d, ex, 328, 28, EYE_DARK, outline=None)
        circle(d, ex - 10, 316, 10, WHITE, outline=None)
    # Wide cheerful smile + cheeks
    ellipse(d, 348, 495, 36, 20, BLUSH, outline=None)
    ellipse(d, 676, 495, 36, 20, BLUSH, outline=None)
    thick_curve(d, quad_bezier((378, 488), (CX, 570), (646, 488), 24), INK, 14)
    return finalize(img)


def draw_f_fire_truck():
    img, d = new_canvas()
    # Extended ladder on top
    poly(d, [(210, 355), (675, 245), (692, 315), (225, 425)], CREAM)
    for t in range(1, 7):
        f = t / 7.0
        x1 = 210 + (675 - 210) * f
        y1 = 355 + (245 - 355) * f
        thick_curve(d, [(x1, y1), (x1 + 16, y1 + 68)], INK, 10)
    # Truck body
    round_rect(d, 155, 425, 870, 685, 46, RED)
    # Yellow stripe
    round_rect(d, 175, 558, 850, 602, 14, YELLOW, outline=None)
    # Cab window
    round_rect(d, 675, 455, 835, 555, 24, BLUE_LIGHT, width=12)
    # Flashing siren light on cab
    round_rect(d, 705, 365, 785, 430, 22, BLUE, width=12)
    # Hose reel panel
    round_rect(d, 225, 455, 430, 545, 18, GRAY_LIGHT, width=10)
    # Wheels
    for wx in (310, 720):
        circle(d, wx, 695, 92, GRAY_DARK)
        circle(d, wx, 695, 48, CREAM, width=12)
        circle(d, wx, 695, 20, GOLD, outline=None)
    return finalize(img)


# =============================================================================
# G: Grapes, Goat, Guitar
# =============================================================================

def draw_g_grapes():
    img, d = new_canvas()
    # Stem & vine curl
    thick_curve(d, quad_bezier((512, 260), (508, 175), (565, 145), 16), BROWN, 24)
    draw_leaf(d, 505, 225, 195, 195, 76, GREEN)
    draw_leaf(d, 525, 230, -20, 165, 62, GREEN_LIGHT)
    # Grape cluster (rows of plump circles)
    rows = [
        (335, [-140, -48, 48, 140]),
        (438, [-135, -45, 45, 135]),
        (540, [-94, 0, 94]),
        (640, [-50, 50]),
        (735, [0]),
    ]
    for ry, xs in rows:
        for dx in xs:
            gx = CX + dx
            circle(d, gx, ry, 68, PURPLE)
            draw_gloss(d, gx - 20, ry - 22, 16, 10, -35, 180)
    # Friendly face on central grape
    draw_kawaii_face(d, CX, 535, scale=0.68, eye_dx=46, smile_y=22)
    return finalize(img)


def draw_g_goat():
    img, d = new_canvas()
    # Little horns
    thick_curve(d, quad_bezier((420, 295), (365, 205), (415, 165), 16), INK, 42)
    thick_curve(d, quad_bezier((420, 295), (365, 205), (415, 165), 16), TAN, 20)
    thick_curve(d, quad_bezier((604, 295), (659, 205), (609, 165), 16), INK, 42)
    thick_curve(d, quad_bezier((604, 295), (659, 205), (609, 165), 16), TAN, 20)
    # Body
    ellipse(d, CX, 685, 205, 145, CREAM)
    # Legs + hooves
    for lx in (385, 465, 559, 639):
        round_rect(d, lx - 26, 750, lx + 26, 865, 18, CREAM)
        round_rect(d, lx - 26, 825, lx + 26, 868, 12, BROWN_DARK, width=10)
    # Ears
    draw_rotated_ellipse(d, 315, 375, 86, 36, -24, CREAM)
    draw_rotated_ellipse(d, 709, 375, 86, 36, 24, CREAM)
    # Head
    ellipse(d, CX, 430, 172, 175, CREAM)
    # Cute beard tuft
    poly(d, [(468, 580), (512, 658), (556, 580)], GRAY_LIGHT)
    # Golden collar bell
    circle(d, CX, 622, 34, GOLD, width=10)
    # Face
    draw_kawaii_face(d, CX, 425, scale=0.95, eye_dx=68, smile_y=52)
    ellipse(d, CX, 486, 28, 18, PINK, outline=None)
    return finalize(img)


def draw_g_guitar():
    img, d = new_canvas()
    # Neck (angled diagonally)
    neck = [(580, 445), (765, 215), (825, 265), (640, 495)]
    poly(d, neck, BROWN)
    # Headstock
    poly(d, [(752, 205), (815, 130), (890, 190), (825, 265)], BROWN_DARK)
    # Tuning pegs
    for px, py in [(770, 148), (802, 120), (868, 228), (892, 198)]:
        circle(d, px, py, 16, GOLD, width=8)
    # Figure-8 acoustic guitar body (angled)
    draw_rotated_ellipse(d, 495, 530, 155, 172, -38, ORANGE)
    draw_rotated_ellipse(d, 365, 675, 205, 215, -38, ORANGE)
    # Smooth waist fill
    draw_rotated_ellipse(d, 435, 600, 145, 145, -38, ORANGE, outline=None)
    # Soundhole
    circle(d, 480, 545, 66, BROWN_DARK, width=14)
    circle(d, 480, 545, 80, None, outline=GOLD, width=8)
    # Bridge
    draw_rotated_ellipse(d, 360, 682, 74, 24, -38, BROWN_DARK, width=8)
    # Strings
    for s in (-14, -5, 5, 14):
        ox, oy = s * 0.78, s * 0.62
        thick_curve(d, [(360 + ox, 682 + oy), (792 + ox, 232 + oy)], CREAM, 5)
    return finalize(img)


# =============================================================================
# H: Honey, Horse, Hat
# =============================================================================

def draw_h_honey():
    img, d = new_canvas()
    # Honey dipper stick poking out top right
    thick_curve(d, [(625, 315), (765, 155)], INK, 34)
    thick_curve(d, [(625, 315), (765, 155)], WOOD, 18)
    draw_rotated_ellipse(d, 765, 155, 52, 34, -48, GOLD)
    # Rounded glass/ceramic honey pot
    ellipse(d, CX, 595, 265, 245, GOLD)
    # Rim
    round_rect(d, 335, 305, 689, 392, 42, BROWN_LIGHT)
    # Dripping golden honey cap
    drip = [
        (345, 365), (679, 365),
        (685, 455), (640, 495), (605, 445),
        (560, 530), (520, 455), (465, 515),
        (420, 445), (370, 485), (340, 440)
    ]
    poly(d, drip, YELLOW)
    # Label medallion
    ellipse(d, CX, 635, 152, 112, CREAM, width=10)
    draw_kawaii_face(d, CX, 635, scale=0.88, eye_dx=58, smile_y=26)
    draw_gloss(d, 325, 560, 22, 62, 16, 180)
    return finalize(img)


def draw_h_horse():
    img, d = new_canvas()
    # Flowing dark mane
    mane = smooth_blob(620, 440, 125, 195, bumps=6, bump_amp=0.14, steps=48)
    poly(d, mane, BROWN_DARK)
    # Neck & chest
    poly(d, [(380, 520), (630, 510), (675, 845), (335, 845)], BROWN)
    # Ears
    poly(d, [(355, 335), (340, 180), (450, 275)], BROWN)
    poly(d, [(620, 335), (635, 180), (525, 275)], BROWN)
    # Head & long friendly snout
    ellipse(d, 488, 410, 168, 175, BROWN)
    ellipse(d, 488, 565, 138, 112, TAN)
    # White forehead blaze
    poly(d, [(462, 275), (514, 275), (502, 445), (474, 445)], CREAM, outline=None)
    # Nostrils
    ellipse(d, 438, 548, 18, 12, BROWN_DARK, outline=None)
    ellipse(d, 538, 548, 18, 12, BROWN_DARK, outline=None)
    # Smile & eyes
    for sx in (-1, 1):
        circle(d, 488 + sx * 76, 398, 22, EYE_DARK, outline=None)
        circle(d, 488 + sx * 76 - 6, 391, 7, WHITE, outline=None)
        ellipse(d, 488 + sx * 108, 452, 26, 15, BLUSH, outline=None)
    thick_curve(d, quad_bezier((430, 608), (488, 646), (546, 608), 16), INK, 12)
    return finalize(img)


def draw_h_hat():
    img, d = new_canvas()
    # Wide sun-hat brim
    ellipse(d, CX, 640, 390, 122, GOLD)
    # Dome crown
    pts = []
    for i in range(48):
        a = math.pi + (i / 47) * math.pi
        pts.append((CX + math.cos(a) * 238, 605 + math.sin(a) * 278))
    pts += [(CX + 238, 630), (CX - 238, 630)]
    poly(d, pts, GOLD)
    # Coral ribbon band
    round_rect(d, 272, 545, 752, 622, 24, CORAL)
    # Playful daisy flower on band
    fx, fy = 668, 565
    for k in range(6):
        a = k * math.tau / 6
        circle(d, fx + math.cos(a) * 34, fy + math.sin(a) * 34, 22, CREAM, width=8)
    circle(d, fx, fy, 22, YELLOW, width=8)
    draw_gloss(d, 385, 420, 26, 62, 28, 170)
    return finalize(img)


# =============================================================================
# I: Ice Cream, Inchworm, Igloo
# =============================================================================

def draw_i_ice_cream():
    img, d = new_canvas()
    # Waffle cone
    poly(d, [(355, 515), (669, 515), (512, 875)], TAN)
    # Waffle grid lines
    for i in range(-2, 4):
        x0 = 375 + i * 55
        thick_curve(d, [(max(365, x0), 530), (min(640, x0 + 115), 725)], BROWN_LIGHT, 8)
        thick_curve(d, [(min(655, x0 + 135), 530), (max(385, x0 + 10), 725)], BROWN_LIGHT, 8)
    poly(d, [(355, 515), (669, 515), (512, 875)], None, outline=INK, width=SW)
    # Bottom mint scoop
    circle(d, CX, 465, 165, MINT)
    for sx in (368, 440, 512, 584, 656):
        circle(d, sx, 515, 46, MINT, width=12)
    # Top strawberry scoop
    circle(d, CX, 315, 148, PINK)
    # Cherry on top
    thick_curve(d, quad_bezier((512, 165), (535, 108), (578, 120), 12), GREEN_DARK, 12)
    circle(d, CX, 165, 44, RED)
    draw_gloss(d, 496, 152, 14, 10, -25)
    # Face on strawberry scoop
    draw_kawaii_face(d, CX, 325, scale=0.86, eye_dx=54, smile_y=26)
    return finalize(img)


def draw_i_inchworm():
    img, d = new_canvas()
    # Cute arched caterpillar/inchworm body segments (back to front)
    segs = [
        (765, 650, 74, GREEN_LIGHT),
        (680, 615, 78, GREEN),
        (600, 495, 82, GREEN_LIGHT),
        (512, 420, 86, GREEN),
        (418, 495, 84, GREEN_LIGHT),
        (340, 610, 84, GREEN),
    ]
    for sx, sy, sr, col in segs:
        circle(d, sx, sy, sr, col)
        # Tiny feet
        if sy > 580:
            circle(d, sx, sy + sr - 4, 20, GREEN_DARK, width=8)
    # Big smiling head
    circle(d, 265, 530, 118, GREEN_LIGHT)
    # Antennae
    thick_curve(d, quad_bezier((225, 425), (185, 325), (155, 315), 14), INK, 14)
    circle(d, 155, 315, 24, GOLD, width=10)
    thick_curve(d, quad_bezier((295, 418), (285, 315), (255, 295), 14), INK, 14)
    circle(d, 255, 295, 24, GOLD, width=10)
    draw_kawaii_face(d, 265, 538, scale=0.82, eye_dx=46, smile_y=26)
    return finalize(img)


def draw_i_igloo():
    img, d = new_canvas()
    # Snow ground pad
    ellipse(d, CX, 755, 385, 76, CREAM)
    # Main snow dome
    pts = []
    for i in range(56):
        a = math.pi + (i / 55) * math.pi
        pts.append((CX + math.cos(a) * 320, 735 + math.sin(a) * 335))
    pts += [(CX + 320, 735), (CX - 320, 735)]
    poly(d, pts, BLUE_LIGHT)
    # Ice brick horizontal lines
    for y in (500, 580, 660):
        dy = 735 - y
        hw = math.sqrt(max(0, 1.0 - (dy / 335.0) ** 2)) * 316
        thick_curve(d, [(CX - hw, y), (CX + hw, y)], TEAL, 8)
    # Vertical staggered brick joints
    for bx, y0, y1 in [(415, 430, 500), (610, 430, 500), (320, 500, 580), (512, 500, 580), (705, 500, 580), (390, 580, 660), (635, 580, 660)]:
        thick_curve(d, [(bx, y0), (bx, y1)], TEAL, 8)
    # Re-stroke outer dome
    poly(d, pts, None, outline=INK, width=SW)
    # Tunnel entrance
    t_pts = []
    for i in range(32):
        a = math.pi + (i / 31) * math.pi
        t_pts.append((CX + math.cos(a) * 130, 735 + math.sin(a) * 165))
    t_pts += [(CX + 130, 735), (CX - 130, 735)]
    poly(d, t_pts, WHITE)
    # Cozy dark blue interior arch
    in_pts = []
    for i in range(28):
        a = math.pi + (i / 27) * math.pi
        in_pts.append((CX + math.cos(a) * 84, 735 + math.sin(a) * 116))
    in_pts += [(CX + 84, 735), (CX - 84, 735)]
    poly(d, in_pts, BLUE_DARK)
    return finalize(img)


# =============================================================================
# J: Juice, Jellyfish, Jacket
# =============================================================================

def draw_j_juice():
    img, d = new_canvas()
    # Bendy striped straw
    straw = [(545, 360), (545, 200), (675, 160)]
    thick_curve(d, straw, INK, 44)
    thick_curve(d, straw, CREAM, 26)
    thick_curve(d, [(545, 265), (545, 225)], CORAL, 26)
    thick_curve(d, [(595, 185), (635, 172)], CORAL, 26)
    # Juice box body
    round_rect(d, 315, 340, 709, 825, 42, ORANGE)
    # Top cream strip
    round_rect(d, 325, 348, 699, 412, 24, CREAM, outline=None)
    thick_curve(d, [(315, 414), (709, 414)], INK, 12)
    # Little orange fruit emblem on carton
    circle(d, CX, 565, 108, YELLOW)
    draw_leaf(d, CX + 10, 462, -32, 85, 34, GREEN)
    draw_kawaii_face(d, CX, 575, scale=0.78, eye_dx=46, smile_y=24)
    draw_gloss(d, 360, 560, 16, 86, 0, 175)
    return finalize(img)


def draw_j_jellyfish():
    img, d = new_canvas()
    # Wavy tentacles
    for tx, amp, phase in [(355, 26, 0.0), (435, 28, 1.2), (512, 24, 2.4), (589, 28, 3.6), (669, 26, 4.8)]:
        pts = [(tx + math.sin(i * 0.65 + phase) * amp, 540 + i * 32) for i in range(11)]
        thick_curve(d, pts, INK, 38)
        thick_curve(d, pts, PURPLE_LIGHT, 20)
    # Scalloped bell dome
    bell = []
    for i in range(44):
        a = math.pi + (i / 43) * math.pi
        bell.append((CX + math.cos(a) * 268, 520 + math.sin(a) * 295))
    # Ruffled bottom rim
    for k in range(5):
        x0 = CX + 268 - k * 107.2
        x1 = x0 - 107.2
        xm = (x0 + x1) * 0.5
        bell += quad_bezier((x0, 520), (xm, 578), (x1, 520), 10)[1:]
    poly(d, bell, PINK)
    # Translucent spots
    for sx, sy, sr in [(375, 365, 28), (645, 355, 24), (560, 290, 20)]:
        circle(d, sx, sy, sr, PINK_SOFT, outline=None)
    draw_gloss(d, 370, 355, 24, 58, 28, 190)
    draw_kawaii_face(d, CX, 435, scale=0.98, eye_dx=64, smile_y=30)
    return finalize(img)


def draw_j_jacket():
    img, d = new_canvas()
    # Sleeves
    poly(d, [(320, 330), (145, 570), (240, 645), (365, 495)], TEAL)
    poly(d, [(704, 330), (879, 570), (784, 645), (659, 495)], TEAL)
    # Sleeve cuffs
    draw_rotated_ellipse(d, 192, 608, 62, 22, 38, GOLD, width=10)
    draw_rotated_ellipse(d, 832, 608, 62, 22, -38, GOLD, width=10)
    # Main torso
    round_rect(d, 310, 305, 714, 805, 48, TEAL)
    # Hood / collar
    poly(d, [(385, 305), (435, 225), (589, 225), (639, 305)], GOLD)
    # Center zipper line
    thick_curve(d, [(CX, 305), (CX, 805)], INK, 14)
    # Cute buttons
    for by in (405, 515, 625, 725):
        circle(d, CX + 34, by, 22, YELLOW, width=8)
    # Cozy pockets
    round_rect(d, 348, 615, 468, 735, 22, BLUE_LIGHT, width=10)
    round_rect(d, 556, 615, 676, 735, 22, BLUE_LIGHT, width=10)
    return finalize(img)


# =============================================================================
# K: Kiwi, Kangaroo, Kite
# =============================================================================

def draw_k_kiwi():
    img, d = new_canvas()
    # Fuzzy brown outer skin
    circle(d, CX, CY, 325, BROWN)
    # Bright green flesh
    circle(d, CX, CY, 282, GREEN_LIGHT, width=12)
    # Pale cream core
    ellipse(d, CX, CY, 112, 92, CREAM, outline=None)
    # Radial lines + black kiwi seeds
    for i in range(14):
        a = (i / 14) * math.tau
        thick_curve(d, [
            (CX + math.cos(a) * 85, CY + math.sin(a) * 70),
            (CX + math.cos(a) * 225, CY + math.sin(a) * 225)
        ], YELLOW_PALE, 7)
        sx = CX + math.cos(a + 0.12) * 162
        sy = CY + math.sin(a + 0.12) * 150
        draw_rotated_ellipse(d, sx, sy, 16, 9, math.degrees(a + 0.12), EYE_DARK, outline=None)
    draw_kawaii_face(d, CX, CY + 10, scale=0.82, eye_dx=50, smile_y=24)
    return finalize(img)


def draw_k_kangaroo():
    img, d = new_canvas()
    # Strong balancing tail
    tail = quad_bezier((630, 720), (835, 760), (885, 665), 20)
    thick_curve(d, tail, INK, 68)
    thick_curve(d, tail, ORANGE, 40)
    # Big hopping feet
    ellipse(d, 405, 835, 110, 38, ORANGE)
    ellipse(d, 585, 835, 110, 38, ORANGE)
    # Body
    ellipse(d, 520, 640, 175, 185, ORANGE)
    # Pouch with adorable baby joey peeking out!
    ellipse(d, 495, 675, 108, 92, TAN)
    # Baby joey head
    circle(d, 495, 608, 52, BROWN_LIGHT, width=10)
    ellipse(d, 468, 545, 16, 36, BROWN_LIGHT, width=8)
    ellipse(d, 522, 545, 16, 36, BROWN_LIGHT, width=8)
    draw_kawaii_face(d, 495, 612, scale=0.45, eye_dx=34, smile_y=18, blush=False)
    # Pouch rim line
    thick_curve(d, quad_bezier((395, 645), (495, 685), (595, 645), 16), INK, 12)
    # Tall ears
    draw_rotated_ellipse(d, 435, 225, 36, 98, -14, ORANGE)
    draw_rotated_ellipse(d, 565, 225, 36, 98, 14, ORANGE)
    draw_rotated_ellipse(d, 435, 228, 16, 62, -14, PINK_SOFT, outline=None)
    draw_rotated_ellipse(d, 565, 228, 16, 62, 14, PINK_SOFT, outline=None)
    # Head
    ellipse(d, 500, 370, 138, 122, ORANGE)
    ellipse(d, 500, 412, 68, 48, TAN, outline=None)
    ellipse(d, 500, 392, 24, 16, BROWN_DARK, outline=None)
    draw_kawaii_face(d, 500, 360, scale=0.80, eye_dx=58, smile_y=55)
    return finalize(img)


def draw_k_kite():
    img, d = new_canvas()
    # Curving kite tail string
    tail = cubic_bezier((512, 665), (415, 765), (620, 815), (485, 895), 28)
    thick_curve(d, tail, INK, 12)
    # Colorful bows along tail
    for bx, by, col in [(468, 735, CORAL), (558, 800, GOLD), (508, 868, TEAL)]:
        poly(d, [(bx - 42, by - 26), (bx, by), (bx - 42, by + 26)], col, width=8)
        poly(d, [(bx + 42, by - 26), (bx, by), (bx + 42, by + 26)], col, width=8)
        circle(d, bx, by, 14, CREAM, width=8)
    # 4-panel diamond kite
    top, right, bot, left = (512, 145), (765, 395), (512, 675), (259, 395)
    center = (512, 395)
    poly(d, [top, right, center], CORAL, width=10)
    poly(d, [top, center, left], GOLD, width=10)
    poly(d, [center, right, bot], TEAL, width=10)
    poly(d, [left, center, bot], MINT, width=10)
    poly(d, [top, right, bot, left], None, outline=INK, width=SW)
    thick_curve(d, [top, bot], (255, 249, 240, 180), 8)
    thick_curve(d, [left, right], (255, 249, 240, 180), 8)
    draw_kawaii_face(d, CX, 382, scale=0.84, eye_dx=60, smile_y=32)
    return finalize(img)


# =============================================================================
# L: Lemon, Lion, Lamp
# =============================================================================

def draw_l_lemon():
    img, d = new_canvas()
    # Leaf on top right
    draw_leaf(d, 635, 330, -35, 195, 72, GREEN)
    # Pointy-ended citrus lemon silhouette
    pts = []
    for i in range(84):
        t = (i / 84) * math.tau
        x = math.cos(t) * 335
        # Slight pointed nibs at left & right ends
        tip = (abs(math.cos(t)) ** 6) * 38 * (1 if math.cos(t) >= 0 else -1)
        y = math.sin(t) * 238
        pts.append((CX + x + tip, CY + 45 + y))
    poly(d, pts, YELLOW)
    draw_gloss(d, 385, 425, 72, 24, -18, 210)
    draw_kawaii_face(d, CX, CY + 55, scale=1.08, eye_dx=72, smile_y=34)
    return finalize(img)


def draw_l_lion():
    img, d = new_canvas()
    # Scalloped golden-orange fluffy mane
    mane = smooth_blob(CX, 465, 305, 295, bumps=14, bump_amp=0.095, steps=112)
    poly(d, mane, ORANGE)
    # Little body below
    ellipse(d, CX, 765, 172, 112, GOLD)
    ellipse(d, 415, 835, 58, 38, GOLD)
    ellipse(d, 609, 835, 58, 38, GOLD)
    # Ears peeking through mane
    for ex in (335, 689):
        circle(d, ex, 285, 56, GOLD)
        circle(d, ex, 285, 28, PINK_SOFT, outline=None)
    # Warm face circle
    circle(d, CX, 465, 205, GOLD)
    # Nose + mouth
    poly(d, [(482, 488), (542, 488), (512, 520)], BROWN_DARK, width=8)
    thick_curve(d, [(CX, 520), (CX, 548)], INK, 10)
    thick_curve(d, quad_bezier((CX - 46, 542), (CX - 22, 574), (CX, 542), 12), INK, 10)
    thick_curve(d, quad_bezier((CX, 542), (CX + 22, 574), (CX + 46, 542), 12), INK, 10)
    for sx in (-1, 1):
        circle(d, CX + sx * 76, 442, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 76 - 6, 435, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 116, 488, 28, 16, BLUSH, outline=None)
    return finalize(img)


def draw_l_lamp():
    img, d = new_canvas()
    # Soft warm light glow beneath shade
    poly(d, [(320, 520), (704, 520), (785, 735), (239, 735)], (254, 240, 168, 130), outline=None)
    # Lamp stand & ceramic base
    round_rect(d, 480, 505, 544, 695, 18, WOOD)
    ellipse(d, CX, 755, 165, 88, TEAL)
    round_rect(d, 355, 795, 669, 845, 22, BLUE_DARK)
    # Pull chain + gold bead
    thick_curve(d, [(602, 525), (602, 622)], INK, 8)
    circle(d, 602, 634, 20, GOLD, width=8)
    # Trapezoid pleated lamp shade
    poly(d, [(345, 220), (679, 220), (765, 525), (259, 525)], YELLOW)
    # Trim bands on shade
    thick_curve(d, [(332, 265), (692, 265)], CORAL, 16)
    thick_curve(d, [(272, 485), (752, 485)], CORAL, 16)
    poly(d, [(345, 220), (679, 220), (765, 525), (259, 525)], None, outline=INK, width=SW)
    draw_kawaii_face(d, CX, 385, scale=0.88, eye_dx=62, smile_y=26)
    return finalize(img)


# =============================================================================
# M: Milk, Monkey, Moon
# =============================================================================

def draw_m_milk():
    img, d = new_canvas()
    # Classic gable-top milk carton
    poly(d, [(310, 380), (512, 235), (714, 380)], CREAM)
    round_rect(d, 375, 190, 649, 245, 16, BLUE)
    round_rect(d, 310, 365, 714, 835, 36, CREAM)
    # Blue storybook stripe band
    round_rect(d, 318, 495, 706, 715, 0, BLUE_LIGHT, outline=None)
    thick_curve(d, [(314, 495), (710, 495)], INK, 10)
    thick_curve(d, [(314, 715), (710, 715)], INK, 10)
    round_rect(d, 310, 365, 714, 835, 36, None, outline=INK, width=SW)
    # Cute drop emblem + smiling face
    draw_kawaii_face(d, CX, 605, scale=0.98, eye_dx=66, smile_y=30)
    draw_gloss(d, 358, 440, 14, 42, 0, 200)
    return finalize(img)


def draw_m_monkey():
    img, d = new_canvas()
    # Curled tail
    tail = cubic_bezier((675, 745), (865, 760), (885, 560), (785, 545), 24)
    thick_curve(d, tail, INK, 54)
    thick_curve(d, tail, BROWN, 28)
    # Body
    ellipse(d, CX, 705, 172, 155, BROWN)
    ellipse(d, CX, 720, 105, 105, TAN, outline=None)
    # Big round ears
    for ex in (268, 756):
        circle(d, ex, 415, 78, BROWN)
        circle(d, ex, 415, 44, TAN, outline=None)
    # Head
    ellipse(d, CX, 435, 212, 185, BROWN)
    # Heart-shaped tan face mask
    circle(d, 445, 398, 92, TAN, outline=None)
    circle(d, 579, 398, 92, TAN, outline=None)
    ellipse(d, CX, 495, 145, 96, TAN, outline=None)
    # Cute tuft on top
    poly(d, [(480, 255), (512, 195), (545, 255)], BROWN, width=10)
    # Face
    draw_kawaii_face(d, CX, 428, scale=1.02, eye_dx=68, smile_y=62)
    # Nostrils
    circle(d, CX - 16, 466, 7, BROWN_DARK, outline=None)
    circle(d, CX + 16, 466, 7, BROWN_DARK, outline=None)
    return finalize(img)


def draw_m_moon():
    img, d = new_canvas()
    # Plump storybook crescent moon using boolean subtraction on alpha mask
    moon_img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    md = ImageDraw.Draw(moon_img)
    circle(md, 495, CY, 330, YELLOW, outline=None)
    # Carve inner crescent smoothly
    pts = []
    # Outer arc from -70 deg to +70 deg going around the left
    for i in range(60):
        a = math.radians(-58 - (i / 59) * 244)
        pts.append((512 + math.cos(a) * 320, CY + math.sin(a) * 320))
    # Inner concave arc back up
    for i in range(44):
        a = math.radians(108 + (i / 43) * 144)
        pts.append((665 + math.cos(a) * 245, CY - 15 + math.sin(a) * 245))
    poly(d, pts, YELLOW)
    # Soft craters
    circle(d, 340, 390, 36, GOLD, outline=None)
    circle(d, 385, 675, 28, GOLD, outline=None)
    # Happy sleepy eyes & blush
    draw_kawaii_face(d, 372, 535, scale=0.82, eye_dx=46, smile_y=28, happy_eyes=True)
    # Twinkling stars beside the moon
    draw_star(d, 745, 315, 76, 34, GOLD, width=12)
    draw_star(d, 795, 510, 48, 22, CREAM, width=10)
    draw_star(d, 680, 440, 34, 15, YELLOW_PALE, width=8)
    return finalize(img)


CARDS_A_TO_M = {
    "a_apple": draw_a_apple,
    "a_alligator": draw_a_alligator,
    "a_airplane": draw_a_airplane,
    "b_banana": draw_b_banana,
    "b_bear": draw_b_bear,
    "b_ball": draw_b_ball,
    "c_cookie": draw_c_cookie,
    "c_cat": draw_c_cat,
    "c_car": draw_c_car,
    "d_donut": draw_d_donut,
    "d_dog": draw_d_dog,
    "d_drum": draw_d_drum,
    "e_egg": draw_e_egg,
    "e_elephant": draw_e_elephant,
    "e_excavator": draw_e_excavator,
    "f_fries": draw_f_fries,
    "f_frog": draw_f_frog,
    "f_fire_truck": draw_f_fire_truck,
    "g_grapes": draw_g_grapes,
    "g_goat": draw_g_goat,
    "g_guitar": draw_g_guitar,
    "h_honey": draw_h_honey,
    "h_horse": draw_h_horse,
    "h_hat": draw_h_hat,
    "i_ice_cream": draw_i_ice_cream,
    "i_inchworm": draw_i_inchworm,
    "i_igloo": draw_i_igloo,
    "j_juice": draw_j_juice,
    "j_jellyfish": draw_j_jellyfish,
    "j_jacket": draw_j_jacket,
    "k_kiwi": draw_k_kiwi,
    "k_kangaroo": draw_k_kangaroo,
    "k_kite": draw_k_kite,
    "l_lemon": draw_l_lemon,
    "l_lion": draw_l_lion,
    "l_lamp": draw_l_lamp,
    "m_milk": draw_m_milk,
    "m_monkey": draw_m_monkey,
    "m_moon": draw_m_moon,
}
