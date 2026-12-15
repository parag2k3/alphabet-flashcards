# Alphabet Flashcards

> Part of the **[Toybox Storybook Arcade](https://github.com/parag2k3/arcade)** — a cohesive, 100% offline, toddler-first collection of tactile wooden & storybook play apps.

A calm, frustration-free **Alphabet Flashcards** app built with **Godot 4.3** for toddlers ages **2–4**, tuned for 16:10 Android tablets (`2560×1600` landscape, 60 FPS) and phones.

## Features

- **78 Hand-Crafted Wooden-Storybook Flashcards (26 Letters × 3 Cards):**
  - Every letter A–Z includes **1 Food**, **1 Animal or Plant**, and **1 Everyday Thing**, illustrated in the warm Toybox Storybook wooden-grain aesthetic with `#4A3728` cocoa-ink outlines.
  - **Toddler-Smart Tricky Letters:** Uses familiar early-literacy favorites instead of obscure words — including **`X` → Mix / Fox / Box** (*"X is in Fox!"* with the ending **`x`** highlighted in Coral), **`U` → Upside-Down Cake / Unicorn / Umbrella**, **`Q` → Quesadilla / Queen Bee / Quilt**, **`V` → Veggies / Violet / Van**, **`Y` → Yogurt / Yak / Yarn**, and **`Z` → Zucchini / Zebra / Zipper**.
- **Joyful Card Victory Animations & Celebrations:**
  - Tapping any card lifts it with an ascending C-Major Pentatonic marimba chord, plays a bespoke 60 FPS **victory animation** on the illustration (apple crunch-bounce, airplane loop, upside-down cake 180° flip, umbrella raindrops, zipper slide, box surprise, rocket blastoff, and more), stamps a golden star, and speaks **"A is for Apple!"**
  - Discovering all 3 cards triggers a rotating **Letter Complete** celebration (**Bubbles**, **Balloons**, **Falling Stars**, or **Confetti**, all poppable on tap!) and turns smoothly to the next letter.
  - Tapping the big carved wooden **Letter Block (`A a`)** bounces it and announces the letter name or phonics sound.
- **High-Quality Studio Offline Audio:**
  - **292 Neural Voiceovers (`en-US-AnaNeural`, `+10 Hz` pitch, `44.1 kHz` `192 kbps` OGG, `-4.0 dBFS` peak)** matching [Toddler Wooden Puzzle](https://github.com/parag2k3/toddler-puzzle), with smooth `-5.5 dB` BGM ducking.
  - **Studio Acoustic SFX & Playroom Lullaby BGM** rendered with FluidSynth + `FluidR3_GM.sf2` (`44.1 kHz` stereo `192 kbps` OGG, strictly C-Major Pentatonic, `-6.0 dBFS` soft-limited).
- **Toddler-First Touch UX & Unified Grown-Ups Menu:**
  - Strict multi-touch pointer tracking (up to 5 fingers), `48 px` edge palm rejection, `>= 1.25×` forgiving hitboxes, 8-second gentle idle hint, Android back-gesture kiosk lock, and zero failure states.
  - **Grown-Ups Menu** protected behind a mandatory **3.0-second press-and-hold** wooden lock badge (or two-finger downward drag):
    - **Letter Order:** `A → Z` or `Shuffled` (Fisher–Yates full cycle before repeating)
    - **Play Mode:** `Explore` (tap any card) or `Find It!` (gentle prompt with zero negative buzzers)
    - **Voice Style:** `A is for...`, `Phonics` (*"A says ah! A is for Apple!"*), or `Simple Word`
    - **Letter Case:** `Both (Aa)`, `UPPER (A)`, or `lower (a)`
    - **After All 3 Cards:** `Auto Next` or `Tap Next`
    - **Show Word Labels**, **A–Z Jump Bar**, **Sound & Voice**, **Background Music**, **Gentle Haptics**, and 2-tap **Reset Stars**

## Development & Verification

```bash
# Regenerate all 78 wooden-storybook cards & launcher icons
python3 tools/generate_card_art.py

# Re-render studio FluidSynth SFX & BGM
python3 tools/render_studio_audio.py

# Re-synthesize en-US-AnaNeural voiceovers
python3 tools/generate_voices.py

# Static Godot 4.3 check & automated test suite
godot --headless --path . --import --quit
godot --headless --path . --check-only --quit
godot --headless --path . --script res://tests/run_tests.gd
```

## Toybox Storybook Arcade Collection

- **Collection Hub:** [parag2k3/arcade](https://github.com/parag2k3/arcade)
- **01 — Sensory Busy Board:** [parag2k3/sensory-busy-board](https://github.com/parag2k3/sensory-busy-board)
- **02 — Sago Vehicle Explorer:** [parag2k3/sago-vehicle-explorer](https://github.com/parag2k3/sago-vehicle-explorer)
- **03 — Particle Kaleidoscope:** [parag2k3/particle-kaleidoscope](https://github.com/parag2k3/particle-kaleidoscope)
- **04 — Animal Chorus Band:** [parag2k3/animal-chorus-band](https://github.com/parag2k3/animal-chorus-band)
- **05 — Peekaboo Family Barn:** [parag2k3/peekaboo-family-barn](https://github.com/parag2k3/peekaboo-family-barn)
- **06 — Physics Ball Run:** [parag2k3/physics-ball-run](https://github.com/parag2k3/physics-ball-run)
- **07 — Sticker Scene Builder:** [parag2k3/sticker-scene-builder](https://github.com/parag2k3/sticker-scene-builder)
- **08 — Storybook Coloring Studio:** [parag2k3/storybook-coloring-studio](https://github.com/parag2k3/storybook-coloring-studio)
- **09 — Toddler Wooden Puzzle:** [parag2k3/toddler-puzzle](https://github.com/parag2k3/toddler-puzzle)

## License

Licensed under the **GNU General Public License v3.0** — see [LICENSE](LICENSE).
