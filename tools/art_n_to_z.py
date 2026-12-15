#!/usr/bin/env python3
"""Hand-crafted wooden-storybook illustrations for letters N through Z (39 cards)."""

import math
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
# N: Noodles, Narwhal, Nest
# =============================================================================

def draw_n_noodles():
    img, d = new_canvas()
    # Chopsticks resting diagonally
    thick_curve(d, [(575, 445), (845, 225)], INK, 30)
    thick_curve(d, [(575, 445), (845, 225)], BROWN_LIGHT, 16)
    thick_curve(d, [(605, 465), (875, 295)], INK, 30)
    thick_curve(d, [(605, 465), (875, 295)], BROWN_LIGHT, 16)
    # Swirling noodle mound
    ellipse(d, CX, 475, 255, 118, YELLOW_PALE)
    for y_off, phase in [(-35, 0.0), (5, 1.3), (42, 2.5)]:
        pts = [(295 + i * 26, 468 + y_off + math.sin(i * 0.8 + phase) * 18) for i in range(18)]
        thick_curve(d, pts, GOLD, 16)
    # Green onion rings
    for gx, gy in [(415, 425), (535, 395), (610, 440)]:
        circle(d, gx, gy, 20, GREEN, width=8)
    # Ceramic bowl
    pts = []
    for i in range(44):
        a = (i / 43) * math.pi
        pts.append((CX + math.cos(a) * 305, 505 + math.sin(a) * 275))
    poly(d, pts, TEAL)
    round_rect(d, 385, 760, 639, 825, 18, BLUE_DARK)
    # Bowl rim stripe
    round_rect(d, 205, 488, 819, 542, 24, CORAL)
    draw_kawaii_face(d, CX, 645, scale=0.95, eye_dx=64, smile_y=28)
    return finalize(img)


def draw_n_narwhal():
    img, d = new_canvas()
    # Spiral unicorn horn tusk
    poly(d, [(695, 420), (885, 235), (745, 465)], YELLOW)
    for t in (0.25, 0.50, 0.72):
        x = 710 + (865 - 710) * t
        y = 435 + (255 - 435) * t
        thick_curve(d, [(x - 16, y - 16), (x + 18, y + 14)], GOLD, 10)
    # Tail flukes
    poly(d, [(255, 575), (145, 485), (165, 585), (135, 675), (275, 625)], TEAL)
    # Plump whale body
    ellipse(d, 495, 565, 265, 175, TEAL)
    ellipse(d, 515, 665, 185, 72, CREAM, outline=None)
    # Cute flipper
    draw_rotated_ellipse(d, 455, 675, 78, 38, 22, TEAL)
    # Soft pastel spots
    for sx, sy, sr in [(395, 480, 26), (470, 445, 20), (345, 540, 22)]:
        circle(d, sx, sy, sr, BLUE_LIGHT, outline=None)
    # Cute face
    circle(d, 645, 545, 22, EYE_DARK, outline=None)
    circle(d, 639, 538, 7, WHITE, outline=None)
    ellipse(d, 678, 588, 28, 16, BLUSH, outline=None)
    thick_curve(d, quad_bezier((632, 608), (668, 636), (705, 606), 14), INK, 10)
    return finalize(img)


def draw_n_nest():
    img, d = new_canvas()
    # Three cozy speckled blue eggs nestled inside
    for ex, ey, ang in [(405, 465, -16), (618, 465, 16), (512, 435, 0)]:
        draw_rotated_ellipse(d, ex, ey, 78, 104, ang, BLUE_LIGHT)
        circle(d, ex - 18, ey - 22, 10, TEAL, outline=None)
        circle(d, ex + 22, ey + 10, 8, TEAL, outline=None)
    # Woven twig bowl
    pts = []
    for i in range(44):
        a = (i / 43) * math.pi
        pts.append((CX + math.cos(a) * 335, 505 + math.sin(a) * 265))
    poly(d, pts, BROWN)
    ellipse(d, CX, 505, 335, 62, BROWN_LIGHT)
    # Overlapping twigs texture
    for y in (555, 615, 675):
        thick_curve(d, quad_bezier((235, y - 18), (CX, y + 48), (789, y - 18), 20), BROWN_DARK, 14)
    for x0, y0, x1, y1 in [(240, 520, 175, 485), (785, 530, 855, 495), (275, 630, 205, 660)]:
        thick_curve(d, [(x0, y0), (x1, y1)], BROWN_DARK, 14)
    # Small green leaf tucked in
    draw_leaf(d, 745, 545, -18, 130, 48, GREEN)
    return finalize(img)


# =============================================================================
# O: Orange, Octopus, Oven
# =============================================================================

def draw_o_orange():
    img, d = new_canvas()
    # Stem & twin leaves
    poly(d, [(495, 240), (490, 165), (534, 165), (528, 240)], BROWN)
    draw_leaf(d, 524, 212, -28, 195, 72, GREEN)
    # Round plump orange
    circle(d, CX, 555, 312, ORANGE)
    # Citrus dimple dots
    for dx, dy in [(680, 420), (725, 470), (700, 520), (315, 645), (345, 695)]:
        circle(d, dx, dy, 10, CORAL, outline=None)
    draw_gloss(d, 360, 405, 28, 72, 25, 210)
    draw_kawaii_face(d, CX, 565, scale=1.12, eye_dx=72, smile_y=36)
    return finalize(img)


def draw_o_octopus():
    img, d = new_canvas()
    # 6 curled playful tentacles radiating below
    tent_specs = [
        [(355, 575), (215, 615), (165, 735), (250, 775)],
        [(415, 605), (305, 725), (295, 835), (385, 845)],
        [(480, 625), (445, 765), (475, 865), (540, 845)],
        [(545, 625), (585, 765), (655, 855), (710, 805)],
        [(610, 605), (715, 715), (815, 755), (835, 675)],
        [(665, 575), (795, 585), (865, 635), (835, 535)],
    ]
    for ctrl in tent_specs:
        pts = cubic_bezier(ctrl[0], ctrl[1], ctrl[2], ctrl[3], 22)
        thick_curve(d, pts, INK, 72)
        thick_curve(d, pts, CORAL, 44)
    # Big round octopus head
    ellipse(d, CX, 435, 238, 212, CORAL)
    # Cute lighter spots
    circle(d, 370, 315, 32, ORANGE_LIGHT, outline=None)
    circle(d, 645, 305, 26, ORANGE_LIGHT, outline=None)
    draw_gloss(d, 395, 320, 22, 48, 30, 175)
    draw_kawaii_face(d, CX, 465, scale=1.08, eye_dx=74, smile_y=34)
    return finalize(img)


def draw_o_oven():
    img, d = new_canvas()
    # Play-kitchen wooden stove/oven
    round_rect(d, 215, 255, 809, 835, 42, CREAM)
    # Top stove burners
    round_rect(d, 215, 255, 809, 385, 36, TEAL)
    # Control knobs
    for kx in (305, 405, 619, 719):
        circle(d, kx, 320, 32, GOLD, width=10)
        thick_curve(d, [(kx, 304), (kx, 326)], INK, 8)
    # Little timer dial in center
    circle(d, CX, 320, 36, CREAM, width=10)
    thick_curve(d, [(CX, 320), (CX + 16, 306)], CORAL, 8)
    # Oven door handle
    round_rect(d, 335, 422, 689, 456, 16, WOOD)
    # Glowing oven window with a baking pie inside!
    round_rect(d, 295, 485, 729, 755, 32, ORANGE_LIGHT)
    # Warm pie silhouette inside
    ellipse(d, CX, 685, 138, 42, GOLD, width=10)
    poly(d, [(395, 685), (629, 685), (595, 738), (429, 738)], CORAL, width=10)
    # Little steam curls
    for sx in (455, 512, 569):
        thick_curve(d, quad_bezier((sx, 615), (sx - 18, 575), (sx + 10, 535), 14), CREAM, 10)
    return finalize(img)


# =============================================================================
# P: Pizza, Penguin, Pillow
# =============================================================================

def draw_p_pizza():
    img, d = new_canvas()
    # Golden crust arc along top
    crust_pts = quad_bezier((215, 305), (CX, 190), (809, 305), 24)
    thick_curve(d, crust_pts, INK, 118)
    thick_curve(d, crust_pts, TAN, 88)
    # Melty cheese triangle
    poly(d, [(235, 325), (789, 325), (512, 855)], YELLOW)
    # Pepperoni circles positioned cleanly around face
    for px, py, pr in [(365, 395, 48), (655, 400, 46), (512, 685, 50), (445, 615, 34)]:
        circle(d, px, py, pr, CORAL, width=12)
        circle(d, px - 12, py - 10, 9, RED_DARK, outline=None)
    # Cute green basil leaf
    draw_leaf(d, 565, 390, -24, 82, 30, GREEN)
    draw_kawaii_face(d, CX, 495, scale=0.86, eye_dx=58, smile_y=28)
    return finalize(img)


def draw_p_penguin():
    img, d = new_canvas()
    # Orange webbed feet
    ellipse(d, 415, 825, 82, 42, ORANGE)
    ellipse(d, 609, 825, 82, 42, ORANGE)
    # Flippers
    draw_rotated_ellipse(d, 275, 575, 58, 138, 22, GRAY_DARK)
    draw_rotated_ellipse(d, 749, 575, 58, 138, -22, GRAY_DARK)
    # Round body
    ellipse(d, CX, 565, 232, 275, GRAY_DARK)
    # White belly & heart face patch
    ellipse(d, CX, 625, 165, 195, CREAM, outline=None)
    circle(d, 445, 425, 82, CREAM, outline=None)
    circle(d, 579, 425, 82, CREAM, outline=None)
    # Cozy coral scarf
    round_rect(d, 340, 505, 684, 565, 28, CORAL)
    round_rect(d, 565, 545, 635, 685, 22, CORAL)
    # Orange diamond beak
    poly(d, [(468, 445), (556, 445), (512, 502)], ORANGE, width=10)
    # Eyes & rosy cheeks
    for sx in (-1, 1):
        circle(d, CX + sx * 68, 412, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 68 - 6, 405, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 108, 456, 26, 15, BLUSH, outline=None)
    return finalize(img)


def draw_p_pillow():
    img, d = new_canvas()
    # Fluffy puffy cushion shape with pinched corners
    pts = []
    pts += quad_bezier((195, 295), (CX, 235), (829, 295), 24)
    pts += quad_bezier((829, 295), (875, CY), (829, 735), 24)[1:]
    pts += quad_bezier((829, 735), (CX, 795), (195, 735), 24)[1:]
    pts += quad_bezier((195, 735), (149, CY), (195, 295), 24)[1:]
    poly(d, pts, PURPLE_LIGHT)
    # Inner stitched border
    in_pts = []
    in_pts += quad_bezier((245, 340), (CX, 292), (779, 340), 18)
    in_pts += quad_bezier((779, 340), (818, CY), (779, 690), 18)[1:]
    in_pts += quad_bezier((779, 690), (CX, 738), (245, 690), 18)[1:]
    in_pts += quad_bezier((245, 690), (206, CY), (245, 340), 18)[1:]
    poly(d, in_pts, None, outline=CREAM, width=10)
    # Cute stars & sleepy smiling face
    draw_star(d, 315, 395, 34, 16, YELLOW, width=8)
    draw_star(d, 710, 395, 34, 16, YELLOW, width=8)
    draw_kawaii_face(d, CX, CY + 12, scale=1.05, eye_dx=72, smile_y=34, happy_eyes=True)
    return finalize(img)


# =============================================================================
# Q: Quesadilla, Queen Bee, Quilt
# =============================================================================

def draw_q_quesadilla():
    img, d = new_canvas()
    # Folded golden toasted tortilla half-moon
    pts = []
    for i in range(48):
        a = math.pi + (i / 47) * math.pi
        pts.append((CX + math.cos(a) * 345, 685 + math.sin(a) * 345))
    pts += [(CX + 345, 685), (CX - 345, 685)]
    poly(d, pts, TAN)
    # Melty golden cheese oozing out bottom edge
    cheese = [
        (195, 685), (829, 685), (795, 740), (725, 710),
        (655, 768), (575, 712), (505, 775), (425, 715),
        (345, 762), (265, 710), (215, 735)
    ]
    poly(d, cheese, YELLOW)
    # Toasty grill marks
    for gx, gy in [(365, 455), (512, 395), (655, 455), (425, 535), (605, 535)]:
        draw_rotated_ellipse(d, gx, gy, 32, 16, -15, BROWN_LIGHT, outline=None)
    # Slice lines + friendly face
    draw_kawaii_face(d, CX, 565, scale=1.0, eye_dx=68, smile_y=32)
    return finalize(img)


def draw_q_queen_bee():
    img, d = new_canvas()
    # Translucent wings
    draw_rotated_ellipse(d, 365, 415, 118, 76, -30, BLUE_LIGHT)
    draw_rotated_ellipse(d, 659, 415, 118, 76, 30, BLUE_LIGHT)
    # Plump bumblebee body
    ellipse(d, CX, 585, 225, 185, YELLOW)
    # Stripes (clipped neatly inside ellipse)
    for sy in (555, 645):
        dy = sy - 585
        hw = math.sqrt(max(0, 1.0 - (dy / 185.0) ** 2)) * 218
        round_rect(d, CX - hw, sy - 22, CX + hw, sy + 22, 12, INK, outline=None)
    ellipse(d, CX, 585, 225, 185, None, outline=INK, width=SW)
    # Cute head
    circle(d, CX, 415, 138, YELLOW)
    # Golden Queen Crown on top!
    crown = [
        (415, 315), (395, 195), (465, 255), (512, 165),
        (559, 255), (629, 195), (609, 315)
    ]
    poly(d, crown, GOLD)
    circle(d, 512, 265, 18, CORAL, width=6)
    circle(d, 448, 278, 12, TEAL, width=6)
    circle(d, 576, 278, 12, TEAL, width=6)
    draw_kawaii_face(d, CX, 422, scale=0.88, eye_dx=54, smile_y=26)
    return finalize(img)


def draw_q_quilt():
    img, d = new_canvas()
    # 3x3 patchwork quilt with stitched squares & rounded frame
    round_rect(d, 190, 190, 834, 834, 48, CREAM)
    colors = [
        [CORAL, GOLD, TEAL],
        [MINT, CREAM, PURPLE_LIGHT],
        [GOLD, TEAL, CORAL],
    ]
    pad = 216
    cell = (808 - 216) // 3
    for r in range(3):
        for c in range(3):
            x0 = pad + c * cell
            y0 = pad + r * cell
            round_rect(d, x0 + 6, y0 + 6, x0 + cell - 6, y0 + cell - 6, 18, colors[r][c], width=10)
    # Golden star in center patch
    draw_star(d, CX, CY, 68, 30, GOLD, width=10)
    # Cute heart/dot accents in corner patches
    for cx, cy in [(314, 314), (710, 314), (314, 710), (710, 710)]:
        circle(d, cx, cy, 24, CREAM, width=8)
    return finalize(img)


# =============================================================================
# R: Raspberries, Rabbit, Rocket
# =============================================================================

def draw_r_raspberries():
    img, d = new_canvas()
    # Green leafy calyx crown
    draw_leaf(d, CX, 285, -145, 165, 58, GREEN)
    draw_leaf(d, CX, 285, -35, 165, 58, GREEN)
    draw_leaf(d, CX, 275, -90, 120, 46, GREEN_LIGHT)
    # Plump raspberry drupelet clusters
    rows = [
        (365, [-145, -50, 50, 145]),
        (465, [-155, -52, 52, 155]),
        (565, [-125, -42, 42, 125]),
        (665, [-82, 0, 82]),
        (755, [-38, 38]),
    ]
    for ry, xs in rows:
        for dx in xs:
            circle(d, CX + dx, ry, 62, CORAL)
            draw_gloss(d, CX + dx - 16, ry - 18, 14, 10, -30, 165)
    draw_kawaii_face(d, CX, 555, scale=0.88, eye_dx=58, smile_y=28)
    return finalize(img)


def draw_r_rabbit():
    img, d = new_canvas()
    # Long bunny ears
    draw_rotated_ellipse(d, 415, 255, 58, 165, -10, CREAM)
    draw_rotated_ellipse(d, 415, 265, 28, 112, -10, PINK_SOFT, outline=None)
    draw_rotated_ellipse(d, 609, 255, 58, 165, 10, CREAM)
    draw_rotated_ellipse(d, 609, 265, 28, 112, 10, PINK_SOFT, outline=None)
    # Fluffy cotton tail peeking right
    circle(d, 695, 745, 58, WHITE)
    # Body
    ellipse(d, CX, 705, 182, 155, CREAM)
    ellipse(d, CX, 725, 110, 96, PINK_SOFT, outline=None)
    # Paws
    ellipse(d, 415, 825, 58, 38, CREAM)
    ellipse(d, 609, 825, 58, 38, CREAM)
    # Head
    ellipse(d, CX, 468, 205, 172, CREAM)
    # Pink bunny nose & smile
    ellipse(d, CX, 488, 24, 16, PINK, width=8)
    thick_curve(d, quad_bezier((CX - 38, 514), (CX - 19, 540), (CX, 512), 12), INK, 10)
    thick_curve(d, quad_bezier((CX, 512), (CX + 19, 540), (CX + 38, 514), 12), INK, 10)
    for sx in (-1, 1):
        circle(d, CX + sx * 74, 445, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 74 - 6, 438, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 114, 486, 28, 16, BLUSH, outline=None)
    return finalize(img)


def draw_r_rocket():
    img, d = new_canvas()
    # Exhaust flame
    poly(d, [(435, 735), (512, 915), (589, 735)], ORANGE)
    poly(d, [(465, 735), (512, 855), (559, 735)], YELLOW, outline=None)
    # Side fins
    poly(d, [(355, 585), (215, 745), (375, 720)], CORAL)
    poly(d, [(669, 585), (809, 745), (649, 720)], CORAL)
    # Main rocket hull
    hull = cubic_bezier((512, 125), (695, 285), (695, 595), (615, 745), 28) + \
           [(409, 745)] + \
           cubic_bezier((409, 745), (329, 595), (329, 285), (512, 125), 28)
    poly(d, hull, CREAM)
    # Red nose cone cap
    nose = cubic_bezier((512, 125), (595, 195), (625, 265), (636, 315), 16) + \
           [(388, 315)] + \
           cubic_bezier((388, 315), (399, 265), (429, 195), (512, 125), 16)
    poly(d, nose, CORAL)
    # Porthole window
    circle(d, CX, 465, 86, TEAL)
    circle(d, CX, 465, 58, BLUE_LIGHT, width=10)
    draw_gloss(d, 492, 445, 22, 14, -30)
    # Bottom stripe
    round_rect(d, 405, 675, 619, 735, 14, GOLD, width=10)
    return finalize(img)


# =============================================================================
# S: Strawberry, Sunflower, Star
# =============================================================================

def draw_s_strawberry():
    img, d = new_canvas()
    # Plump heart-berry shape
    pts = cubic_bezier((512, 855), (225, 705), (205, 345), (512, 310), 32) + \
          cubic_bezier((512, 310), (819, 345), (799, 705), (512, 855), 32)[1:]
    poly(d, pts, RED)
    # Leafy green crown
    for ang in (-155, -125, -90, -55, -25):
        draw_leaf(d, CX, 315, ang, 165, 56, GREEN)
    poly(d, [(495, 310), (490, 215), (534, 215), (528, 310)], GREEN_DARK)
    # Cute yellow seeds
    for sx, sy in [(350, 445), (674, 445), (345, 575), (679, 575), (415, 715), (609, 715), (512, 765)]:
        ellipse(d, sx, sy, 10, 18, YELLOW, width=6)
    draw_gloss(d, 355, 425, 20, 52, 16, 190)
    draw_kawaii_face(d, CX, 555, scale=1.02, eye_dx=68, smile_y=32)
    return finalize(img)


def draw_s_sunflower():
    img, d = new_canvas()
    # Stem & leaves
    round_rect(d, 488, 635, 536, 875, 18, GREEN)
    draw_leaf(d, 496, 765, 198, 175, 64, GREEN)
    draw_leaf(d, 528, 745, -18, 175, 64, GREEN_LIGHT)
    # Ring of 14 sunny petals
    fcx, fcy = CX, 435
    for i in range(14):
        a = (i / 14) * math.tau
        px = fcx + math.cos(a) * 205
        py = fcy + math.sin(a) * 205
        draw_rotated_ellipse(d, px, py, 86, 44, math.degrees(a), YELLOW if i % 2 == 0 else GOLD, width=12)
    # Warm cocoa flower center
    circle(d, fcx, fcy, 152, BROWN)
    circle(d, fcx, fcy, 128, BROWN_LIGHT, outline=None)
    draw_kawaii_face(d, fcx, fcy + 8, scale=0.92, eye_dx=56, smile_y=28)
    return finalize(img)


def draw_s_star():
    img, d = new_canvas()
    # Plump rounded 5-point storybook star
    pts = []
    for i in range(100):
        t = (i / 100) * math.tau
        # Smooth rounded star formula
        r = 285 + 95 * math.cos(5 * (t + math.pi / 2))
        pts.append((CX + math.cos(t) * r, CY + 15 + math.sin(t) * r))
    poly(d, pts, YELLOW)
    draw_gloss(d, 445, 365, 22, 46, 20, 200)
    draw_kawaii_face(d, CX, CY + 22, scale=1.02, eye_dx=66, smile_y=32)
    return finalize(img)


# =============================================================================
# T: Taco, Turtle, Train
# =============================================================================

def draw_t_taco():
    img, d = new_canvas()
    # Lettuce, tomato, & cheese peeking out top!
    for lx, ly in [(295, 425), (395, 370), (512, 355), (629, 370), (729, 425)]:
        circle(d, lx, ly, 78, GREEN_LIGHT)
    for tx, ty in [(360, 410), (512, 385), (664, 410)]:
        circle(d, tx, ty, 54, RED)
    for cx, cy in [(435, 415), (585, 415)]:
        round_rect(d, cx - 34, cy - 18, cx + 34, cy + 18, 10, YELLOW, width=8)
    # Crunchy golden taco shell in front
    pts = []
    for i in range(48):
        a = math.pi + (i / 47) * math.pi
        pts.append((CX + math.cos(a) * 345, 735 + math.sin(a) * 315))
    pts += [(CX + 345, 735), (CX - 345, 735)]
    poly(d, pts, GOLD)
    # Toasted tortilla speckles
    for sx, sy in [(310, 625), (710, 625), (365, 545), (665, 545)]:
        circle(d, sx, sy, 12, BROWN_LIGHT, outline=None)
    draw_kawaii_face(d, CX, 610, scale=1.0, eye_dx=68, smile_y=32)
    return finalize(img)


def draw_t_turtle():
    img, d = new_canvas()
    # Legs & tail
    ellipse(d, 355, 695, 62, 54, GREEN_LIGHT)
    ellipse(d, 635, 695, 62, 54, GREEN_LIGHT)
    poly(d, [(220, 635), (155, 620), (225, 665)], GREEN_LIGHT, width=10)
    # Friendly head peeking out right
    circle(d, 765, 545, 105, GREEN_LIGHT)
    circle(d, 795, 520, 20, EYE_DARK, outline=None)
    circle(d, 789, 514, 7, WHITE, outline=None)
    ellipse(d, 818, 562, 24, 14, BLUSH, outline=None)
    thick_curve(d, quad_bezier((765, 578), (795, 608), (830, 576), 14), INK, 10)
    # Domed shell
    pts = []
    for i in range(44):
        a = math.pi + (i / 43) * math.pi
        pts.append((485 + math.cos(a) * 265, 645 + math.sin(a) * 245))
    pts += [(485 + 265, 645), (485 - 265, 645)]
    poly(d, pts, GREEN)
    # Hexagon shell pattern
    poly(d, [(420, 485), (550, 485), (585, 555), (550, 615), (420, 615), (385, 555)], TEAL, width=10)
    round_rect(d, 210, 618, 758, 668, 24, GOLD)
    return finalize(img)


def draw_t_train():
    img, d = new_canvas()
    # Puff of white steam above smokestack
    for sx, sy, sr in [(685, 255, 42), (735, 215, 52), (795, 195, 42)]:
        circle(d, sx, sy, sr, CREAM, width=10)
    # Smokestack
    poly(d, [(645, 425), (625, 315), (725, 315), (705, 425)], RED)
    # Cab & roof
    round_rect(d, 225, 335, 475, 675, 28, TEAL)
    round_rect(d, 195, 300, 505, 355, 20, CORAL)
    round_rect(d, 265, 385, 435, 505, 20, BLUE_LIGHT, width=12)
    # Boiler
    round_rect(d, 465, 425, 795, 675, 42, BLUE)
    # Gold boiler stripes
    round_rect(d, 555, 432, 592, 668, 8, GOLD, outline=None)
    round_rect(d, 695, 432, 732, 668, 8, GOLD, outline=None)
    # Cowcatcher front
    poly(d, [(790, 585), (885, 695), (790, 695)], CORAL)
    # Wheels
    for wx, wr in [(335, 96), (565, 76), (725, 76)]:
        circle(d, wx, 705, wr, RED)
        circle(d, wx, 705, wr * 0.48, GOLD, width=10)
    return finalize(img)


# =============================================================================
# U: Upside-Down Cake, Unicorn, Umbrella
# =============================================================================

def draw_u_upside_down_cake():
    img, d = new_canvas()
    # Plate
    ellipse(d, CX, 785, 345, 68, CREAM)
    # Golden sponge cake cylinder
    round_rect(d, 265, 435, 759, 770, 38, GOLD)
    # Caramelized pineapple rings & cherries on top!
    ellipse(d, CX, 435, 248, 88, ORANGE_LIGHT)
    for px, py in [(385, 435), (512, 412), (639, 435)]:
        circle(d, px, py, 64, YELLOW, width=10)
        circle(d, px, py, 26, RED, width=8)
    # Caramel drips
    drip = [
        (268, 455), (756, 455), (752, 535), (705, 510),
        (655, 575), (595, 515), (525, 585), (465, 515),
        (395, 570), (335, 510), (272, 540)
    ]
    poly(d, drip, ORANGE, width=10)
    draw_kawaii_face(d, CX, 655, scale=0.95, eye_dx=64, smile_y=28)
    return finalize(img)


def draw_u_unicorn():
    img, d = new_canvas()
    # Pastel rainbow mane behind head
    for my, col in [(335, CORAL), (405, GOLD), (475, MINT), (545, TEAL), (615, PURPLE)]:
        circle(d, 635, my, 68, col, width=10)
    # Neck
    poly(d, [(395, 525), (615, 525), (665, 845), (345, 845)], CREAM)
    # Golden unicorn horn!
    poly(d, [(468, 305), (512, 125), (556, 305)], GOLD)
    thick_curve(d, [(482, 245), (542, 232)], YELLOW_PALE, 10)
    thick_curve(d, [(492, 195), (532, 185)], YELLOW_PALE, 10)
    # Ears
    poly(d, [(365, 345), (335, 215), (445, 295)], CREAM)
    poly(d, [(615, 345), (645, 215), (535, 295)], CREAM)
    # Head + pink muzzle
    ellipse(d, 495, 445, 175, 165, CREAM)
    ellipse(d, 495, 565, 132, 88, PINK_SOFT)
    # Cute tuft
    circle(d, 465, 310, 42, PURPLE_LIGHT, width=10)
    circle(d, 525, 300, 38, PINK, width=10)
    draw_kawaii_face(d, 495, 445, scale=0.95, eye_dx=68, smile_y=115)
    return finalize(img)


def draw_u_umbrella():
    img, d = new_canvas()
    # Curved wooden J-handle
    thick_curve(d, [(CX, 225), (CX, 765)], INK, 34)
    thick_curve(d, [(CX, 225), (CX, 765)], BROWN, 18)
    hook = quad_bezier((CX, 765), (CX, 875), (415, 845), 20)
    thick_curve(d, hook, INK, 42)
    thick_curve(d, hook, BROWN, 22)
    # Scalloped colorful umbrella canopy
    canopy = []
    for i in range(44):
        a = math.pi + (i / 43) * math.pi
        canopy.append((CX + math.cos(a) * 345, 535 + math.sin(a) * 285))
    # 4 scallops along bottom
    for k in range(4):
        x0 = CX + 345 - k * 172.5
        x1 = x0 - 172.5
        xm = (x0 + x1) * 0.5
        canopy += quad_bezier((x0, 535), (xm, 488), (x1, 535), 12)[1:]
    poly(d, canopy, TEAL)
    # Center panels in sunny Coral & Gold
    p_mid = [(CX, 250), (340, 515), (512, 515)]
    poly(d, [(CX, 250), (340, 515), (CX, 515)], CORAL, width=10)
    poly(d, [(CX, 250), (CX, 515), (684, 515)], GOLD, width=10)
    poly(d, canopy, None, outline=INK, width=SW)
    # Cute raindrops floating near canopy
    for rx, ry in [(255, 295), (775, 315), (795, 625)]:
        poly(d, [(rx, ry - 34), (rx + 22, ry + 8), (rx, ry + 26), (rx - 22, ry + 8)], BLUE_LIGHT, width=8)
    return finalize(img)


# =============================================================================
# V: Veggies, Violet, Van
# =============================================================================

def draw_v_veggies():
    img, d = new_canvas()
    # Broccoli florets (left)
    for bx, by, br in [(310, 395, 74), (395, 355, 82), (455, 425, 70)]:
        circle(d, bx, by, br, GREEN)
    # Carrot (center-right)
    draw_leaf(d, 595, 295, -110, 125, 42, GREEN_LIGHT)
    draw_leaf(d, 610, 295, -60, 125, 42, GREEN)
    poly(d, [(515, 355), (685, 355), (600, 635)], ORANGE)
    # Tomato (right)
    circle(d, 705, 495, 92, RED)
    draw_leaf(d, 705, 415, -135, 72, 26, GREEN)
    draw_leaf(d, 705, 415, -45, 72, 26, GREEN)
    # Woven wooden veggie basket in front
    poly(d, [(215, 515), (809, 515), (735, 815), (289, 815)], TAN)
    for y in (595, 675, 755):
        thick_curve(d, [(245, y), (779, y)], BROWN_LIGHT, 12)
    for x in (345, 455, 569, 679):
        thick_curve(d, [(x, 520), (x, 810)], BROWN_LIGHT, 12)
    round_rect(d, 195, 495, 829, 548, 24, BROWN_LIGHT)
    return finalize(img)


def draw_v_violet():
    img, d = new_canvas()
    # Stem & heart-shaped violet leaves
    round_rect(d, 492, 575, 532, 855, 16, GREEN)
    draw_leaf(d, 498, 745, 195, 210, 92, GREEN)
    draw_leaf(d, 526, 745, -15, 210, 92, GREEN_LIGHT)
    # 5 lush purple violet petals
    fcx, fcy = CX, 435
    for i in range(5):
        a = -math.pi / 2 + i * math.tau / 5
        px = fcx + math.cos(a) * 145
        py = fcy + math.sin(a) * 145
        circle(d, px, py, 118, PURPLE if i % 2 == 0 else PURPLE_LIGHT)
    # Sunny yellow center + face
    circle(d, fcx, fcy, 108, YELLOW)
    draw_kawaii_face(d, fcx, fcy + 6, scale=0.78, eye_dx=48, smile_y=22)
    return finalize(img)


def draw_v_van():
    img, d = new_canvas()
    # Friendly rounded camper van body
    round_rect(d, 165, 345, 855, 685, 72, MINT)
    # Cream top half
    round_rect(d, 173, 353, 847, 515, 64, CREAM, outline=None)
    thick_curve(d, [(172, 515), (848, 515)], INK, 12)
    # Windows
    round_rect(d, 225, 385, 415, 500, 22, BLUE_LIGHT, width=12)
    round_rect(d, 445, 385, 615, 500, 22, BLUE_LIGHT, width=12)
    round_rect(d, 645, 385, 805, 500, 22, BLUE_LIGHT, width=12)
    # Re-stroke outer body
    round_rect(d, 165, 345, 855, 685, 72, None, outline=INK, width=SW)
    # Headlight & bumper
    circle(d, 835, 595, 32, YELLOW, width=10)
    round_rect(d, 785, 635, 880, 678, 18, GRAY_LIGHT, width=10)
    # Wheels
    for wx in (325, 705):
        circle(d, wx, 695, 94, GRAY_DARK)
        circle(d, wx, 695, 48, CREAM, width=12)
        circle(d, wx, 695, 20, CORAL, outline=None)
    return finalize(img)


# =============================================================================
# W: Watermelon, Whale, Wagon
# =============================================================================

def draw_w_watermelon():
    img, d = new_canvas()
    # Juicy half-moon watermelon slice
    outer = []
    for i in range(48):
        a = (i / 47) * math.pi
        outer.append((CX + math.cos(a) * 355, 415 + math.sin(a) * 355))
    poly(d, outer, GREEN)
    rind = []
    for i in range(48):
        a = (i / 47) * math.pi
        rind.append((CX + math.cos(a) * 310, 415 + math.sin(a) * 310))
    poly(d, rind, CREAM, width=8)
    flesh = []
    for i in range(48):
        a = (i / 47) * math.pi
        flesh.append((CX + math.cos(a) * 282, 415 + math.sin(a) * 282))
    poly(d, flesh, CORAL, width=8)
    thick_curve(d, [(157, 415), (867, 415)], INK, SW)
    # Little black seeds
    for sx, sy, ang in [(345, 515, 25), (679, 515, -25), (415, 615, 14), (609, 615, -14), (512, 645, 0)]:
        draw_rotated_ellipse(d, sx, sy, 12, 22, ang, EYE_DARK, outline=None)
    draw_kawaii_face(d, CX, 515, scale=0.95, eye_dx=64, smile_y=28)
    return finalize(img)


def draw_w_whale():
    img, d = new_canvas()
    # Water spout!
    thick_curve(d, quad_bezier((512, 345), (505, 215), (425, 195), 16), BLUE_LIGHT, 26)
    thick_curve(d, quad_bezier((512, 345), (519, 215), (599, 195), 16), BLUE_LIGHT, 26)
    circle(d, 415, 200, 26, BLUE_LIGHT, width=10)
    circle(d, 609, 200, 26, BLUE_LIGHT, width=10)
    # Tail flukes on right
    poly(d, [(735, 595), (875, 485), (845, 595), (885, 685), (715, 645)], BLUE)
    # Big chubby blue whale body
    ellipse(d, 465, 565, 285, 205, BLUE)
    # Cream grooved belly
    belly = []
    for i in range(36):
        a = math.radians(15 + (i / 35) * 150)
        belly.append((445 + math.cos(a) * 245, 605 + math.sin(a) * 155))
    poly(d, belly, CREAM, width=10)
    for bx in (325, 395, 465, 535):
        thick_curve(d, [(bx, 665), (bx, 745)], BLUE_LIGHT, 10)
    # Flipper
    draw_rotated_ellipse(d, 545, 695, 76, 38, -22, BLUE)
    # Eye & big smile
    circle(d, 315, 525, 24, EYE_DARK, outline=None)
    circle(d, 308, 518, 8, WHITE, outline=None)
    ellipse(d, 355, 568, 28, 16, BLUSH, outline=None)
    thick_curve(d, quad_bezier((220, 615), (305, 665), (385, 615), 16), INK, 12)
    return finalize(img)


def draw_w_wagon():
    img, d = new_canvas()
    # Pull handle extending left
    thick_curve(d, [(285, 555), (155, 365)], INK, 24)
    thick_curve(d, [(285, 555), (155, 365)], GRAY_DARK, 12)
    ellipse(d, 145, 345, 42, 32, GOLD)
    # Cute stacked wooden blocks riding inside!
    round_rect(d, 365, 365, 485, 485, 18, YELLOW)
    round_rect(d, 505, 395, 625, 485, 18, TEAL)
    round_rect(d, 645, 355, 765, 485, 18, MINT)
    # Classic red wooden pull wagon bed
    round_rect(d, 265, 465, 855, 675, 36, RED)
    # Side wood railing trim
    round_rect(d, 285, 485, 835, 525, 14, GOLD, width=10)
    # Wheels
    for wx in (385, 735):
        circle(d, wx, 695, 96, GRAY_DARK)
        circle(d, wx, 695, 50, CREAM, width=12)
        circle(d, wx, 695, 22, RED, outline=None)
    return finalize(img)


# =============================================================================
# X: Mix (Cake Batter Bowl), Fox, Box  — "X is in Mix / Fox / Box!"
# =============================================================================

def draw_x_mix():
    img, d = new_canvas()
    # Wooden mixing spoon sticking out!
    thick_curve(d, [(565, 485), (725, 195)], INK, 42)
    thick_curve(d, [(565, 485), (725, 195)], WOOD, 24)
    draw_rotated_ellipse(d, 732, 185, 42, 62, 28, WOOD)
    # Fluffy cake batter swirl puffing up
    batter = smooth_blob(485, 445, 225, 105, bumps=7, bump_amp=0.10, steps=56)
    poly(d, batter, CREAM)
    # Colorful rainbow sprinkles in batter!
    for sx, sy, col in [(365, 415, CORAL), (455, 385, TEAL), (545, 405, GOLD), (415, 455, MINT), (605, 435, PINK)]:
        circle(d, sx, sy, 18, col, width=6)
    # Mixing bowl
    pts = []
    for i in range(44):
        a = (i / 43) * math.pi
        pts.append((CX + math.cos(a) * 320, 485 + math.sin(a) * 305))
    poly(d, pts, CORAL)
    round_rect(d, 185, 468, 839, 526, 26, GOLD)
    draw_kawaii_face(d, CX, 645, scale=0.98, eye_dx=66, smile_y=30)
    return finalize(img)


def draw_x_fox():
    img, d = new_canvas()
    # Big fluffy white-tipped tail!
    tail = quad_bezier((645, 735), (895, 715), (855, 495), 24) + quad_bezier((855, 495), (745, 565), (625, 655), 24)
    poly(d, tail, ORANGE)
    poly(d, [(815, 565), (862, 488), (882, 575)], CREAM, width=10)
    # Body
    ellipse(d, 495, 705, 175, 150, ORANGE)
    ellipse(d, 495, 735, 102, 102, CREAM, outline=None)
    # Pointy fox ears
    poly(d, [(315, 375), (295, 175), (455, 295)], ORANGE)
    poly(d, [(338, 345), (326, 225), (425, 305)], BROWN_DARK, outline=None)
    poly(d, [(675, 375), (695, 175), (535, 295)], ORANGE)
    poly(d, [(652, 345), (664, 225), (565, 305)], BROWN_DARK, outline=None)
    # Fox head (wider cheeks, pointed chin)
    head = [(275, 445), (355, 305), (635, 305), (715, 445), (495, 595)]
    poly(d, head, ORANGE)
    # White cheek fur patches
    poly(d, [(280, 448), (445, 485), (495, 592), (345, 535)], CREAM, width=8)
    poly(d, [(710, 448), (545, 485), (495, 592), (645, 535)], CREAM, width=8)
    # Nose & eyes
    circle(d, 495, 558, 24, BROWN_DARK, outline=None)
    for sx in (-1, 1):
        circle(d, 495 + sx * 86, 425, 22, EYE_DARK, outline=None)
        circle(d, 495 + sx * 86 - 6, 418, 7, WHITE, outline=None)
        ellipse(d, 495 + sx * 124, 468, 26, 14, BLUSH, outline=None)
    return finalize(img)


def draw_x_box():
    img, d = new_canvas()
    # Open cardboard/toy box with playful golden star & ribbons popping out!
    # Back open flaps
    poly(d, [(245, 415), (175, 305), (475, 285), (512, 415)], BROWN_LIGHT)
    poly(d, [(779, 415), (849, 305), (549, 285), (512, 415)], BROWN_LIGHT)
    # Surprise golden star peeking out!
    draw_star(d, CX, 315, 118, 52, YELLOW, width=12)
    # Main front box cube
    round_rect(d, 235, 415, 789, 815, 28, TAN)
    # Red gift ribbon cross
    round_rect(d, 472, 422, 552, 808, 8, CORAL, outline=None)
    round_rect(d, 242, 575, 782, 655, 8, CORAL, outline=None)
    round_rect(d, 235, 415, 789, 815, 28, None, outline=INK, width=SW)
    # Front folded lip flap
    poly(d, [(235, 415), (789, 415), (825, 495), (199, 495)], WOOD)
    draw_kawaii_face(d, CX, 615, scale=0.92, eye_dx=64, smile_y=28)
    return finalize(img)


# =============================================================================
# Y: Yogurt, Yak, Yarn
# =============================================================================

def draw_y_yogurt():
    img, d = new_canvas()
    # Spoon sticking out
    thick_curve(d, [(585, 395), (745, 215)], INK, 34)
    thick_curve(d, [(585, 395), (745, 215)], TEAL, 18)
    # Creamy yogurt swirl top + strawberry on top
    ellipse(d, CX, 415, 225, 82, CREAM)
    circle(d, 455, 365, 68, CREAM, width=12)
    circle(d, 565, 375, 62, CREAM, width=12)
    circle(d, 512, 315, 54, PINK, width=10)
    # Yogurt cup body
    poly(d, [(275, 425), (749, 425), (685, 825), (339, 825)], PINK_SOFT)
    round_rect(d, 255, 405, 769, 468, 26, CORAL)
    draw_kawaii_face(d, CX, 625, scale=0.98, eye_dx=66, smile_y=32)
    return finalize(img)


def draw_y_yak():
    img, d = new_canvas()
    # Curved horns
    thick_curve(d, quad_bezier((345, 325), (225, 265), (275, 175), 18), INK, 54)
    thick_curve(d, quad_bezier((345, 325), (225, 265), (275, 175), 18), CREAM, 28)
    thick_curve(d, quad_bezier((679, 325), (799, 265), (749, 175), 18), INK, 54)
    thick_curve(d, quad_bezier((679, 325), (799, 265), (749, 175), 18), CREAM, 28)
    # Shaggy body
    shag = smooth_blob(CX, 665, 245, 175, bumps=10, bump_amp=0.07, steps=72)
    poly(d, shag, BROWN_DARK)
    # Hooves
    round_rect(d, 355, 765, 435, 865, 24, BROWN)
    round_rect(d, 589, 765, 669, 865, 24, BROWN)
    # Fluffy yak head
    head = smooth_blob(CX, 445, 225, 195, bumps=10, bump_amp=0.06, steps=72)
    poly(d, head, BROWN)
    # Big warm tan snout
    ellipse(d, CX, 535, 132, 86, TAN)
    ellipse(d, CX - 42, 520, 18, 12, BROWN_DARK, outline=None)
    ellipse(d, CX + 42, 520, 18, 12, BROWN_DARK, outline=None)
    # Shaggy bangs
    for bx in (425, 485, 545, 600):
        circle(d, bx, 315, 48, BROWN_DARK, width=10)
    for sx in (-1, 1):
        circle(d, CX + sx * 76, 425, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 76 - 6, 418, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 124, 468, 28, 16, BLUSH, outline=None)
    thick_curve(d, quad_bezier((CX - 46, 565), (CX, 598), (CX + 46, 565), 16), INK, 10)
    return finalize(img)


def draw_y_yarn():
    img, d = new_canvas()
    # Unspooling trailing yarn strand
    strand = cubic_bezier((665, 725), (845, 795), (875, 615), (765, 595), 24)
    thick_curve(d, strand, INK, 40)
    thick_curve(d, strand, PURPLE, 22)
    # Knitting needles crossed behind
    thick_curve(d, [(215, 245), (795, 765)], INK, 30)
    thick_curve(d, [(215, 245), (795, 765)], WOOD, 16)
    circle(d, 215, 245, 34, GOLD)
    thick_curve(d, [(805, 245), (225, 765)], INK, 30)
    thick_curve(d, [(805, 245), (225, 765)], WOOD, 16)
    circle(d, 805, 245, 34, GOLD)
    # Plump round yarn ball
    circle(d, CX, 525, 265, PURPLE)
    # Layered curving yarn wrap lines
    for dy in (-105, -35, 35, 105):
        thick_curve(d, quad_bezier((295, 525 + dy), (CX, 465 + dy), (729, 525 + dy), 20), PURPLE_LIGHT, 14)
    for dx in (-110, -30, 50, 125):
        thick_curve(d, quad_bezier((512 + dx, 295), (465 + dx, 525), (512 + dx, 755), 20), INK, 10)
    circle(d, CX, 525, 265, None, outline=INK, width=SW)
    return finalize(img)


# =============================================================================
# Z: Zucchini, Zebra, Zipper
# =============================================================================

def draw_z_zucchini():
    img, d = new_canvas()
    # Stem cap on top-right
    poly(d, [(665, 295), (735, 205), (795, 255), (715, 345)], GREEN_DARK)
    # Plump gently curved zucchini squash
    draw_rotated_ellipse(d, CX, 535, 315, 152, -32, GREEN)
    # Subtle lighter green stripes along length
    for off in (-45, 0, 45):
        thick_curve(d, [(320 + off * 0.5, 665 + off * 0.8), (675 + off * 0.5, 425 + off * 0.8)], GREEN_LIGHT, 16)
    draw_rotated_ellipse(d, CX, 535, 315, 152, -32, None, outline=INK, width=SW)
    draw_gloss(d, 415, 475, 56, 20, -32, 185)
    draw_kawaii_face(d, CX, 545, scale=0.95, eye_dx=64, smile_y=30)
    return finalize(img)


def draw_z_zebra():
    img, d = new_canvas()
    # Spiky striped mohawk mane
    for mx, my in [(475, 235), (512, 220), (549, 235)]:
        poly(d, [(mx - 24, 295), (mx, my - 35), (mx + 24, 295)], GRAY_DARK, width=8)
    # Body
    ellipse(d, CX, 705, 195, 155, CREAM)
    for sy in (655, 725):
        thick_curve(d, [(345, sy), (445, sy + 18)], GRAY_DARK, 22)
        thick_curve(d, [(579, sy + 18), (679, sy)], GRAY_DARK, 22)
    ellipse(d, CX, 705, 195, 155, None, outline=INK, width=SW)
    # Ears
    poly(d, [(345, 335), (325, 195), (440, 275)], CREAM)
    poly(d, [(679, 335), (699, 195), (584, 275)], CREAM)
    # Head
    ellipse(d, CX, 435, 185, 175, CREAM)
    # Iconic bold zebra stripes on cheeks & forehead
    for y in (335, 385, 435):
        thick_curve(d, [(338, y), (415, y + 18)], GRAY_DARK, 18)
        thick_curve(d, [(686, y), (609, y + 18)], GRAY_DARK, 18)
    poly(d, [(482, 268), (542, 268), (512, 345)], GRAY_DARK, outline=None)
    ellipse(d, CX, 435, 185, 175, None, outline=INK, width=SW)
    # Soft gray muzzle
    ellipse(d, CX, 555, 128, 86, GRAY_LIGHT)
    ellipse(d, CX - 42, 540, 18, 12, GRAY_DARK, outline=None)
    ellipse(d, CX + 42, 540, 18, 12, GRAY_DARK, outline=None)
    for sx in (-1, 1):
        circle(d, CX + sx * 76, 425, 22, EYE_DARK, outline=None)
        circle(d, CX + sx * 76 - 6, 418, 7, WHITE, outline=None)
        ellipse(d, CX + sx * 116, 468, 26, 14, BLUSH, outline=None)
    thick_curve(d, quad_bezier((CX - 42, 588), (CX, 616), (CX + 42, 588), 14), INK, 10)
    return finalize(img)


def draw_z_zipper():
    img, d = new_canvas()
    # Two fabric halves opening in a V at the top!
    poly(d, [(215, 205), (415, 205), (485, 495), (485, 835), (215, 835)], TEAL)
    poly(d, [(809, 205), (609, 205), (539, 495), (539, 835), (809, 835)], TEAL)
    # Closed teeth below slider
    for ty in range(535, 815, 36):
        round_rect(d, 465, ty, 512, ty + 22, 8, GOLD, width=8)
        round_rect(d, 512, ty + 14, 559, ty + 36, 8, GOLD, width=8)
    # Open V teeth above slider
    for i in range(6):
        t = i / 5.0
        lx = 475 - t * 80
        rx = 549 + t * 80
        ty = 465 - t * 235
        round_rect(d, lx - 24, ty - 12, lx + 24, ty + 12, 8, GOLD, width=8)
        round_rect(d, rx - 24, ty - 12, rx + 24, ty + 12, 8, GOLD, width=8)
    # Big chunky coral zipper pull slider!
    round_rect(d, 448, 455, 576, 555, 24, CORAL)
    round_rect(d, 462, 525, 562, 695, 38, GOLD)
    round_rect(d, 490, 585, 534, 655, 18, TEAL, width=10)
    return finalize(img)


CARDS_N_TO_Z = {
    "n_noodles": draw_n_noodles,
    "n_narwhal": draw_n_narwhal,
    "n_nest": draw_n_nest,
    "o_orange": draw_o_orange,
    "o_octopus": draw_o_octopus,
    "o_oven": draw_o_oven,
    "p_pizza": draw_p_pizza,
    "p_penguin": draw_p_penguin,
    "p_pillow": draw_p_pillow,
    "q_quesadilla": draw_q_quesadilla,
    "q_queen_bee": draw_q_queen_bee,
    "q_quilt": draw_q_quilt,
    "r_raspberries": draw_r_raspberries,
    "r_rabbit": draw_r_rabbit,
    "r_rocket": draw_r_rocket,
    "s_strawberry": draw_s_strawberry,
    "s_sunflower": draw_s_sunflower,
    "s_star": draw_s_star,
    "t_taco": draw_t_taco,
    "t_turtle": draw_t_turtle,
    "t_train": draw_t_train,
    "u_upside_down_cake": draw_u_upside_down_cake,
    "u_unicorn": draw_u_unicorn,
    "u_umbrella": draw_u_umbrella,
    "v_veggies": draw_v_veggies,
    "v_violet": draw_v_violet,
    "v_van": draw_v_van,
    "w_watermelon": draw_w_watermelon,
    "w_whale": draw_w_whale,
    "w_wagon": draw_w_wagon,
    "x_mix": draw_x_mix,
    "x_fox": draw_x_fox,
    "x_box": draw_x_box,
    "y_yogurt": draw_y_yogurt,
    "y_yak": draw_y_yak,
    "y_yarn": draw_y_yarn,
    "z_zucchini": draw_z_zucchini,
    "z_zebra": draw_z_zebra,
    "z_zipper": draw_z_zipper,
}
