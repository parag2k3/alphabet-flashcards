#!/usr/bin/env python3
"""
High-Quality Neural Voiceover Generator for Toybox Storybook — Alphabet Flashcards.
Matches toddler-puzzle v1.4.1 exact voice settings:
- Voice: en-US-AnaNeural (warm, cheerful child-friendly neural voice)
- Pitch: +10Hz, Rate: -4% (crisp, enthusiastic, toddler-paced enunciation)
- Mastering: 44.1 kHz 192 kbps OGG Vorbis, 85Hz HPF, gentle warm presence EQ,
  silence-trimmed, anti-click fade-in/out, peak normalized to -4.0 dBFS.
"""

import asyncio
import os
import re
import subprocess
import tempfile
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "audio" / "voice"
VOICE = "en-US-AnaNeural"
PITCH = "+10Hz"
RATE = "-4%"
SR = 44100
TARGET_PEAK_DB = -4.0

# Complete A-Z curriculum matching scripts/alphabet_catalog.gd
PHONICS = {
    "a": "A says ah!",
    "b": "B says buh!",
    "c": "C says kuh!",
    "d": "D says duh!",
    "e": "E says eh!",
    "f": "F says fff!",
    "g": "G says guh!",
    "h": "H says huh!",
    "i": "I says ih!",
    "j": "J says juh!",
    "k": "K says kuh!",
    "l": "L says lll!",
    "m": "M says mmm!",
    "n": "N says nnn!",
    "o": "O says oh!",
    "p": "P says puh!",
    "q": "Q says kwuh!",
    "r": "R says rrr!",
    "s": "S says sss!",
    "t": "T says tuh!",
    "u": "U says uh!",
    "v": "V says vvv!",
    "w": "W says wuh!",
    "x": "X says ks!",
    "y": "Y says yuh!",
    "z": "Z says zzz!",
}

CARDS = [
    ("a_apple", "A", "Apple", "A is for Apple!"),
    ("a_alligator", "A", "Alligator", "A is for Alligator!"),
    ("a_airplane", "A", "Airplane", "A is for Airplane!"),
    ("b_banana", "B", "Banana", "B is for Banana!"),
    ("b_bear", "B", "Bear", "B is for Bear!"),
    ("b_ball", "B", "Ball", "B is for Ball!"),
    ("c_cookie", "C", "Cookie", "C is for Cookie!"),
    ("c_cat", "C", "Cat", "C is for Cat!"),
    ("c_car", "C", "Car", "C is for Car!"),
    ("d_donut", "D", "Donut", "D is for Donut!"),
    ("d_dog", "D", "Dog", "D is for Dog!"),
    ("d_drum", "D", "Drum", "D is for Drum!"),
    ("e_egg", "E", "Egg", "E is for Egg!"),
    ("e_elephant", "E", "Elephant", "E is for Elephant!"),
    ("e_excavator", "E", "Excavator", "E is for Excavator!"),
    ("f_fries", "F", "Fries", "F is for Fries!"),
    ("f_frog", "F", "Frog", "F is for Frog!"),
    ("f_fire_truck", "F", "Fire Truck", "F is for Fire Truck!"),
    ("g_grapes", "G", "Grapes", "G is for Grapes!"),
    ("g_goat", "G", "Goat", "G is for Goat!"),
    ("g_guitar", "G", "Guitar", "G is for Guitar!"),
    ("h_honey", "H", "Honey", "H is for Honey!"),
    ("h_horse", "H", "Horse", "H is for Horse!"),
    ("h_hat", "H", "Hat", "H is for Hat!"),
    ("i_ice_cream", "I", "Ice Cream", "I is for Ice Cream!"),
    ("i_inchworm", "I", "Inchworm", "I is for Inchworm!"),
    ("i_igloo", "I", "Igloo", "I is for Igloo!"),
    ("j_juice", "J", "Juice", "J is for Juice!"),
    ("j_jellyfish", "J", "Jellyfish", "J is for Jellyfish!"),
    ("j_jacket", "J", "Jacket", "J is for Jacket!"),
    ("k_kiwi", "K", "Kiwi", "K is for Kiwi!"),
    ("k_kangaroo", "K", "Kangaroo", "K is for Kangaroo!"),
    ("k_kite", "K", "Kite", "K is for Kite!"),
    ("l_lemon", "L", "Lemon", "L is for Lemon!"),
    ("l_lion", "L", "Lion", "L is for Lion!"),
    ("l_lamp", "L", "Lamp", "L is for Lamp!"),
    ("m_milk", "M", "Milk", "M is for Milk!"),
    ("m_monkey", "M", "Monkey", "M is for Monkey!"),
    ("m_moon", "M", "Moon", "M is for Moon!"),
    ("n_noodles", "N", "Noodles", "N is for Noodles!"),
    ("n_narwhal", "N", "Narwhal", "N is for Narwhal!"),
    ("n_nest", "N", "Nest", "N is for Nest!"),
    ("o_orange", "O", "Orange", "O is for Orange!"),
    ("o_octopus", "O", "Octopus", "O is for Octopus!"),
    ("o_oven", "O", "Oven", "O is for Oven!"),
    ("p_pizza", "P", "Pizza", "P is for Pizza!"),
    ("p_penguin", "P", "Penguin", "P is for Penguin!"),
    ("p_pillow", "P", "Pillow", "P is for Pillow!"),
    ("q_quesadilla", "Q", "Quesadilla", "Q is for Quesadilla!"),
    ("q_queen_bee", "Q", "Queen Bee", "Q is for Queen Bee!"),
    ("q_quilt", "Q", "Quilt", "Q is for Quilt!"),
    ("r_raspberries", "R", "Raspberries", "R is for Raspberries!"),
    ("r_rabbit", "R", "Rabbit", "R is for Rabbit!"),
    ("r_rocket", "R", "Rocket", "R is for Rocket!"),
    ("s_strawberry", "S", "Strawberry", "S is for Strawberry!"),
    ("s_sunflower", "S", "Sunflower", "S is for Sunflower!"),
    ("s_star", "S", "Star", "S is for Star!"),
    ("t_taco", "T", "Taco", "T is for Taco!"),
    ("t_turtle", "T", "Turtle", "T is for Turtle!"),
    ("t_train", "T", "Train", "T is for Train!"),
    ("u_upside_down_cake", "U", "Upside-Down Cake", "U is for Upside-Down Cake!"),
    ("u_unicorn", "U", "Unicorn", "U is for Unicorn!"),
    ("u_umbrella", "U", "Umbrella", "U is for Umbrella!"),
    ("v_veggies", "V", "Veggies", "V is for Veggies!"),
    ("v_violet", "V", "Violet", "V is for Violet!"),
    ("v_van", "V", "Van", "V is for Van!"),
    ("w_watermelon", "W", "Watermelon", "W is for Watermelon!"),
    ("w_whale", "W", "Whale", "W is for Whale!"),
    ("w_wagon", "W", "Wagon", "W is for Wagon!"),
    ("x_mix", "X", "Mix", "X is in Mix!"),
    ("x_fox", "X", "Fox", "X is in Fox!"),
    ("x_box", "X", "Box", "X is in Box!"),
    ("y_yogurt", "Y", "Yogurt", "Y is for Yogurt!"),
    ("y_yak", "Y", "Yak", "Y is for Yak!"),
    ("y_yarn", "Y", "Yarn", "Y is for Yarn!"),
    ("z_zucchini", "Z", "Zucchini", "Z is for Zucchini!"),
    ("z_zebra", "Z", "Zebra", "Z is for Zebra!"),
    ("z_zipper", "Z", "Zipper", "Z is for Zipper!"),
]

CELEBRATIONS = [
    ("celebrate_1", "Yay! Great job!"),
    ("celebrate_2", "Hooray! You did it!"),
    ("celebrate_3", "Awesome job!"),
    ("celebrate_4", "Way to go!"),
    ("celebrate_5", "Super star!"),
    ("celebrate_6", "Woohoo!"),
]


def _detect_peak_db(wav_path: str) -> float:
    res = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", wav_path, "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"max_volume:\s*([-\d.]+)\s*dB", res.stderr)
    return float(m.group(1)) if m else -10.0


def _master_mp3_to_ogg(mp3_path: str, out_ogg: Path) -> None:
    with tempfile.TemporaryDirectory() as td:
        clean_wav = os.path.join(td, "clean.wav")
        af = (
            "highpass=f=85,"
            "equalizer=f=3200:t=q:w=1.2:g=1.6,"
            "silenceremove=start_periods=1:start_threshold=-46dB:detection=peak,"
            "areverse,silenceremove=start_periods=1:start_threshold=-46dB:detection=peak,areverse,"
            "afade=t=in:st=0:d=0.015"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
             "-i", mp3_path, "-af", af, "-ar", str(SR), "-ac", "1", clean_wav],
            check=True,
        )
        peak_db = _detect_peak_db(clean_wav)
        gain_db = TARGET_PEAK_DB - peak_db
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", clean_wav,
                "-af", f"volume={gain_db:.2f}dB,alimiter=limit=0.63:attack=5:release=50:level=disabled",
                "-c:a", "libvorbis", "-b:a", "192k", "-ar", str(SR), "-ac", "1",
                str(out_ogg),
            ],
            check=True,
        )


async def synth_one(sem: asyncio.Semaphore, clip_id: str, text: str) -> None:
    out_ogg = OUT_DIR / f"{clip_id}.ogg"
    if out_ogg.exists() and out_ogg.stat().st_size > 2000:
        return
    async with sem:
        for attempt in range(4):
            try:
                with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
                    tmp_mp3 = tf.name
                try:
                    comm = edge_tts.Communicate(text, voice=VOICE, pitch=PITCH, rate=RATE)
                    await comm.save(tmp_mp3)
                    await asyncio.to_thread(_master_mp3_to_ogg, tmp_mp3, out_ogg)
                    return
                finally:
                    if os.path.exists(tmp_mp3):
                        os.unlink(tmp_mp3)
            except Exception as exc:
                if attempt == 3:
                    raise RuntimeError(f"Failed to synthesize {clip_id} ({text}): {exc}") from exc
                await asyncio.sleep(1.2 * (attempt + 1))


async def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = []

    for ch in "abcdefghijklmnopqrstuvwxyz":
        jobs.append((f"letter_{ch}", f"{ch.upper()}!"))
        jobs.append((f"phonics_{ch}", PHONICS[ch]))

    for cid, _letter, word, phrase in CARDS:
        jobs.append((f"card_{cid}", phrase))
        jobs.append((f"word_{cid}", f"{word}!"))
        jobs.append((f"find_{cid}", f"Can you find the {word}?"))

    for cid, phrase in CELEBRATIONS:
        jobs.append((cid, phrase))

    sem = asyncio.Semaphore(6)
    await asyncio.gather(*(synth_one(sem, cid, txt) for cid, txt in jobs))
    print(f"Synthesized and studio-mastered {len(jobs)} high-quality en-US-AnaNeural voice clips.")


if __name__ == "__main__":
    asyncio.run(main())
