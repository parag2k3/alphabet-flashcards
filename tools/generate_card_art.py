#!/usr/bin/env python3
"""
Master art pipeline for Toybox Storybook — Alphabet Flashcards.
Generates:
- 78 crisp 512x512 RGBA wooden-storybook illustrations (2x supersampled)
- Matching Toybox Storybook wooden stamp icon.svg, icon_192.png, and 432x432 adaptive icons
- Category badge icons (Food, Animal/Plant, Thing)
- Optional visual QA contact sheets for human/agent inspection
"""

import os
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from art_a_to_m import CARDS_A_TO_M
from art_n_to_z import CARDS_N_TO_Z
from art_helpers import (
    INK, CREAM, LINEN, WOOD, WOOD_BORDER, CORAL, GOLD, MINT, TEAL, GREEN, RED, YELLOW,
    new_canvas, finalize, circle, round_rect, poly, draw_leaf, draw_star,
)

ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <!-- 1. Rounded wooden-stamp badge (Toybox Storybook standard) -->
  <rect x="8" y="8" width="176" height="176" rx="38"
        fill="#F5E6CE" stroke="#C9A97E" stroke-width="10"/>

  <!-- 2. Dashed stitched inner border -->
  <rect x="20" y="20" width="152" height="152" rx="28"
        fill="none" stroke="#DFC7A7" stroke-width="3.5" stroke-dasharray="10,7"/>

  <!-- 3. App-specific center illustration: 3 playful wooden ABC blocks -->
  <g id="abc-blocks" stroke="#4A3728" stroke-width="3.5" stroke-linejoin="round">
    <!-- Top center block 'A' (Coral) -->
    <g transform="translate(96,64) rotate(-6)">
      <rect x="-28" y="-26" width="56" height="52" rx="12" fill="#E86F5C"/>
      <rect x="-21" y="-19" width="42" height="38" rx="7" fill="#FFF9F0" stroke-width="2.5"/>
      <path d="M-11,13 L0,-13 L11,13 M-7,4 L7,4" fill="none" stroke="#4A3728" stroke-width="4.5" stroke-linecap="round"/>
    </g>
    <!-- Bottom left block 'B' (Sky Teal) -->
    <g transform="translate(65,122) rotate(5)">
      <rect x="-28" y="-26" width="56" height="52" rx="12" fill="#4FA3B8"/>
      <rect x="-21" y="-19" width="42" height="38" rx="7" fill="#FFF9F0" stroke-width="2.5"/>
      <path d="M-9,-12 L-9,12 M-9,-12 L2,-12 C9,-12 9,0 1,0 L-9,0 M-9,0 L3,0 C11,0 11,12 2,12 L-9,12"
            fill="none" stroke="#4A3728" stroke-width="4.2" stroke-linecap="round"/>
    </g>
    <!-- Bottom right block 'C' (Meadow Mint) -->
    <g transform="translate(127,122) rotate(-5)">
      <rect x="-28" y="-26" width="56" height="52" rx="12" fill="#68C294"/>
      <rect x="-21" y="-19" width="42" height="38" rx="7" fill="#FFF9F0" stroke-width="2.5"/>
      <path d="M10,-8 C5,-15 -10,-14 -10,0 C-10,14 5,15 10,8"
            fill="none" stroke="#4A3728" stroke-width="4.5" stroke-linecap="round"/>
    </g>
  </g>

  <!-- 4. Golden Toybox Star collection emblem — top-right corner -->
  <polygon points="150,24 155,36 168,37 158,45 161,58 150,51 139,58 142,45 132,37 145,36"
           fill="#F4B860" stroke="#4A3728" stroke-width="3" stroke-linejoin="round"/>
</svg>
"""

ADAPTIVE_FG_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="432" height="432" viewBox="0 0 432 432">
  <g transform="translate(72, 72) scale(1.5)">
    <rect x="20" y="20" width="152" height="152" rx="28"
          fill="none" stroke="#DFC7A7" stroke-width="3.5" stroke-dasharray="10,7"/>
    <g stroke="#4A3728" stroke-width="3.5" stroke-linejoin="round">
      <g transform="translate(96,64) rotate(-6)">
        <rect x="-28" y="-26" width="56" height="52" rx="12" fill="#E86F5C"/>
        <rect x="-21" y="-19" width="42" height="38" rx="7" fill="#FFF9F0" stroke-width="2.5"/>
        <path d="M-11,13 L0,-13 L11,13 M-7,4 L7,4" fill="none" stroke="#4A3728" stroke-width="4.5" stroke-linecap="round"/>
      </g>
      <g transform="translate(65,122) rotate(5)">
        <rect x="-28" y="-26" width="56" height="52" rx="12" fill="#4FA3B8"/>
        <rect x="-21" y="-19" width="42" height="38" rx="7" fill="#FFF9F0" stroke-width="2.5"/>
        <path d="M-9,-12 L-9,12 M-9,-12 L2,-12 C9,-12 9,0 1,0 L-9,0 M-9,0 L3,0 C11,0 11,12 2,12 L-9,12"
              fill="none" stroke="#4A3728" stroke-width="4.2" stroke-linecap="round"/>
      </g>
      <g transform="translate(127,122) rotate(-5)">
        <rect x="-28" y="-26" width="56" height="52" rx="12" fill="#68C294"/>
        <rect x="-21" y="-19" width="42" height="38" rx="7" fill="#FFF9F0" stroke-width="2.5"/>
        <path d="M10,-8 C5,-15 -10,-14 -10,0 C-10,14 5,15 10,8"
              fill="none" stroke="#4A3728" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    </g>
    <polygon points="150,24 155,36 168,37 158,45 161,58 150,51 139,58 142,45 132,37 145,36"
             fill="#F4B860" stroke="#4A3728" stroke-width="3" stroke-linejoin="round"/>
  </g>
</svg>
"""


def generate_icons():
    ui_dir = ROOT / "assets" / "art" / "ui"
    ui_dir.mkdir(parents=True, exist_ok=True)

    svg_path = ROOT / "icon.svg"
    svg_path.write_text(ICON_SVG, encoding="utf-8")

    # Render crisp 192x192 PNG via rsvg-convert
    subprocess.run(
        ["rsvg-convert", "-w", "192", "-h", "192", str(svg_path), "-o", str(ROOT / "icon_192.png")],
        check=True,
    )

    # Adaptive foreground (432x432 transparent) + solid wooden stamp background
    fg_svg = ui_dir / "_tmp_fg.svg"
    fg_svg.write_text(ADAPTIVE_FG_SVG, encoding="utf-8")
    subprocess.run(
        ["rsvg-convert", "-w", "432", "-h", "432", str(fg_svg), "-o", str(ui_dir / "icon_adaptive_fg.png")],
        check=True,
    )
    fg_svg.unlink()

    bg = Image.new("RGBA", (432, 432), (245, 230, 206, 255))
    bd = ImageDraw.Draw(bg)
    bd.rectangle([0, 0, 431, 431], outline=(201, 169, 126, 255), width=24)
    bg.save(ui_dir / "icon_adaptive_bg.png")

    # Three cute 128x128 category badges (food, nature, thing)
    # Food badge: tiny apple
    img, d = new_canvas()
    circle(d, 512, 512, 420, CORAL)
    circle(d, 512, 565, 230, CREAM)
    draw_leaf(d, 520, 325, -35, 195, 76, MINT)
    finalize(img, add_grain=False).resize((128, 128), Image.Resampling.LANCZOS).save(ui_dir / "badge_food.png")

    # Nature badge: friendly leaf/paw
    img, d = new_canvas()
    circle(d, 512, 512, 420, MINT)
    circle(d, 512, 585, 135, CREAM)
    for px, py in [(345, 435), (455, 345), (569, 345), (679, 435)]:
        circle(d, px, py, 64, CREAM)
    finalize(img, add_grain=False).resize((128, 128), Image.Resampling.LANCZOS).save(ui_dir / "badge_nature.png")

    # Thing badge: golden star toy
    img, d = new_canvas()
    circle(d, 512, 512, 420, TEAL)
    draw_star(d, 512, 522, 265, 118, YELLOW, width=22)
    finalize(img, add_grain=False).resize((128, 128), Image.Resampling.LANCZOS).save(ui_dir / "badge_thing.png")


def build_contact_sheet(card_ids, cards_dir: Path, out_path: Path, cols: int = 6):
    thumb = 240
    pad = 16
    rows = (len(card_ids) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * (thumb + pad) + pad, rows * (thumb + pad) + pad), (243, 230, 211, 255))
    sd = ImageDraw.Draw(sheet)
    for idx, cid in enumerate(card_ids):
        r, c = divmod(idx, cols)
        x = pad + c * (thumb + pad)
        y = pad + r * (thumb + pad)
        sd.rounded_rectangle([x, y, x + thumb, y + thumb], radius=20, fill=(255, 249, 240, 255), outline=(201, 169, 126, 255), width=4)
        im = Image.open(cards_dir / f"{cid}.png").resize((thumb - 20, thumb - 28), Image.Resampling.LANCZOS)
        sheet.alpha_composite(im, (x + 10, y + 6))
        sd.text((x + 12, y + thumb - 24), cid, fill=(74, 55, 40, 255))
    sheet.convert("RGB").save(out_path, quality=92)


def main():
    cards_dir = ROOT / "assets" / "art" / "cards"
    cards_dir.mkdir(parents=True, exist_ok=True)

    all_cards = {}
    all_cards.update(CARDS_A_TO_M)
    all_cards.update(CARDS_N_TO_Z)
    assert len(all_cards) == 78, f"Expected 78 cards, got {len(all_cards)}"

    for cid, fn in all_cards.items():
        img = fn()
        assert img.size == (512, 512) and img.mode == "RGBA"
        img.save(cards_dir / f"{cid}.png", optimize=True)

    generate_icons()

    if len(sys.argv) > 1 and sys.argv[1] == "--sheets":
        out_dir = Path(sys.argv[2])
        out_dir.mkdir(parents=True, exist_ok=True)
        build_contact_sheet(list(CARDS_A_TO_M.keys()), cards_dir, out_dir / "cards_a_to_m.jpg")
        build_contact_sheet(list(CARDS_N_TO_Z.keys()), cards_dir, out_dir / "cards_n_to_z.jpg")

    print(f"Generated {len(all_cards)} wooden-storybook cards + launcher & UI icons cleanly.")


if __name__ == "__main__":
    main()
