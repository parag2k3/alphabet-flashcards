#!/usr/bin/env python3
"""
Studio-Quality Audio Renderer for Toybox Storybook — Alphabet Flashcards.
Renders 44.1 kHz Stereo 192 kbps OGG Vorbis SFX & seamless playroom BGM using
FluidSynth + FluidR3_GM.sf2 (real sampled acoustic instruments) + FFmpeg mastering.
Strictly quantized to C Major Pentatonic (C4, D4, E4, G4, A4, C5, D5, E5, G5)
with soft envelopes and normalized to -6.0 dBFS peak.
"""

import os
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "audio" / "sfx"
SF2_PATH = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
SR = 44100
TPQ = 480

# C Major Pentatonic MIDI notes
C3, D3, E3, G3, A3 = 48, 50, 52, 55, 57
C4, D4, E4, G4, A4 = 60, 62, 64, 67, 69
C5, D5, E5, G5, A5 = 72, 74, 76, 79, 81
C6 = 84

# GM Acoustic Instruments
CELESTA = 8
GLOCKENSPIEL = 9
VIBRAPHONE = 11
MARIMBA = 12
HARP = 46
PIZZICATO = 45
KALIMBA = 108


def _vlq(val: int) -> bytes:
    buf = [val & 0x7F]
    val >>= 7
    while val:
        buf.append((val & 0x7F) | 0x80)
        val >>= 7
    return bytes(reversed(buf))


def write_midi(path: str, bpm: float, events: list, total_beats: float) -> None:
    us_per_beat = int(round(60_000_000 / bpm))
    track_events = [(0, 0, bytes([0xFF, 0x51, 0x03]) + us_per_beat.to_bytes(3, "big"))]
    for beat, prio, msg in events:
        tick = max(0, int(round(beat * TPQ)))
        track_events.append((tick, prio, msg))
    track_events.append((int(round(total_beats * TPQ)), 99, bytes([0xFF, 0x2F, 0x00])))
    track_events.sort(key=lambda e: (e[0], e[1]))

    trk = bytearray()
    last_tick = 0
    for tick, _prio, msg in track_events:
        trk.extend(_vlq(max(0, tick - last_tick)))
        trk.extend(msg)
        last_tick = tick

    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1, TPQ)
    track_chunk = b"MTrk" + struct.pack(">I", len(trk)) + bytes(trk)
    with open(path, "wb") as f:
        f.write(header + track_chunk)


def prog(ch: int, program: int) -> bytes:
    return bytes([0xC0 | ch, program & 0x7F])


def cc(ch: int, ctrl: int, val: int) -> bytes:
    return bytes([0xB0 | ch, ctrl & 0x7F, val & 0x7F])


def add_note(ev: list, ch: int, beat: float, dur: float, note: int, vel: int) -> None:
    ev.append((beat, 20, bytes([0x90 | ch, note & 0x7F, max(1, min(127, vel))])))
    ev.append((beat + max(0.06, dur), 10, bytes([0x80 | ch, note & 0x7F, 0])))


def detect_max_volume_db(wav_path: str) -> float:
    res = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", wav_path, "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"max_volume:\s*([-\d.]+)\s*dB", res.stderr)
    return float(m.group(1)) if m else -12.0


def render_midi_to_ogg(events: list, bpm: float, total_beats: float, out_ogg: Path,
                       target_peak_db: float = -6.0, loop_slice_beats: float = 0.0) -> None:
    with tempfile.TemporaryDirectory() as td:
        mid_path = os.path.join(td, "in.mid")
        raw_wav = os.path.join(td, "raw.wav")
        proc_wav = os.path.join(td, "proc.wav")

        write_midi(mid_path, bpm, events, total_beats)
        subprocess.run(
            [
                "fluidsynth", "-ni", "-F", raw_wav, "-r", str(SR),
                "-g", "0.85", "-R", "1", "-C", "0",
                SF2_PATH, mid_path,
            ],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
        )

        # If seamless loop slicing is requested, slice exact [loop_samples : 2 * loop_samples]
        if loop_slice_beats > 0.0:
            loop_sec = loop_slice_beats * (60.0 / bpm)
            loop_frames = int(round(loop_sec * SR))
            with wave.open(raw_wav, "rb") as wf:
                params = wf.getparams()
                nch = wf.getnchannels()
                sw = wf.getsampwidth()
                raw_bytes = wf.readframes(wf.getnframes())
            frame_bytes = nch * sw
            start_b = loop_frames * frame_bytes
            end_b = 2 * loop_frames * frame_bytes
            sliced = raw_bytes[start_b:end_b]
            with wave.open(proc_wav, "wb") as wf:
                wf.setparams(params)
                wf.writeframes(sliced)
            af_chain = "highpass=f=45,lowpass=f=15000"
        else:
            proc_wav = raw_wav
            # Soft >=15ms attack, >=120ms tail fade, warm living-room EQ
            af_chain = (
                "highpass=f=50,lowpass=f=15500,"
                "afade=t=in:st=0:d=0.016,"
                "areverse,silenceremove=start_periods=1:start_threshold=-55dB:detection=peak,"
                "afade=t=in:st=0:d=0.14,areverse"
            )

        pre_wav = os.path.join(td, "pre.wav")
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
             "-i", proc_wav, "-af", af_chain, "-ar", str(SR), "-ac", "2", pre_wav],
            check=True,
        )

        peak_db = detect_max_volume_db(pre_wav)
        gain_db = target_peak_db - peak_db
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", pre_wav,
                "-af", f"volume={gain_db:.2f}dB,alimiter=limit=0.50:attack=5:release=60:level=disabled",
                "-c:a", "libvorbis", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
                str(out_ogg),
            ],
            check=True,
        )


def build_sfx():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. card_tap_1.ogg: Warm Marimba C4 + G4
    ev = [(0, 1, prog(0, MARIMBA)), (0, 2, cc(0, 91, 45))]
    add_note(ev, 0, 0.0, 0.45, C4, 88)
    add_note(ev, 0, 0.08, 0.55, G4, 96)
    render_midi_to_ogg(ev, 120, 1.8, OUT_DIR / "card_tap_1.ogg", -6.0)

    # 2. card_tap_2.ogg: Warm Marimba E4 + A4
    ev = [(0, 1, prog(0, MARIMBA)), (0, 2, cc(0, 91, 45))]
    add_note(ev, 0, 0.0, 0.45, E4, 90)
    add_note(ev, 0, 0.08, 0.55, A4, 98)
    render_midi_to_ogg(ev, 120, 1.8, OUT_DIR / "card_tap_2.ogg", -6.0)

    # 3. card_tap_3.ogg: Bright Marimba + Celesta G4 + C5 + E5
    ev = [
        (0, 1, prog(0, MARIMBA)), (0, 2, cc(0, 91, 50)),
        (0, 1, prog(1, CELESTA)), (0, 2, cc(1, 91, 55)),
    ]
    add_note(ev, 0, 0.0, 0.45, G4, 92)
    add_note(ev, 0, 0.08, 0.55, C5, 100)
    add_note(ev, 1, 0.14, 0.65, E5, 86)
    render_midi_to_ogg(ev, 120, 2.0, OUT_DIR / "card_tap_3.ogg", -6.0)

    # 4. card_replay.ogg: Gentle playful glockenspiel sparkle D5 -> G5
    ev = [(0, 1, prog(0, CELESTA)), (0, 2, cc(0, 91, 55))]
    add_note(ev, 0, 0.0, 0.38, D5, 82)
    add_note(ev, 0, 0.10, 0.55, G5, 88)
    render_midi_to_ogg(ev, 120, 1.8, OUT_DIR / "card_replay.ogg", -6.2)

    # 5. letter_tap.ogg: Warm wooden kalimba + marimba C5 -> E5
    ev = [
        (0, 1, prog(0, KALIMBA)), (0, 2, cc(0, 91, 40)),
        (0, 1, prog(1, MARIMBA)), (0, 2, cc(1, 91, 45)),
    ]
    add_note(ev, 1, 0.0, 0.45, C5, 92)
    add_note(ev, 0, 0.06, 0.55, E5, 88)
    render_midi_to_ogg(ev, 120, 1.8, OUT_DIR / "letter_tap.ogg", -6.0)

    # 6. letter_complete.ogg: Joyful C Major Pentatonic Harp + Glockenspiel fanfare
    ev = [
        (0, 1, prog(0, HARP)), (0, 2, cc(0, 91, 60)),
        (0, 1, prog(1, GLOCKENSPIEL)), (0, 2, cc(1, 91, 55)),
        (0, 1, prog(2, MARIMBA)), (0, 2, cc(2, 91, 45)),
    ]
    arp = [C4, D4, E4, G4, A4, C5, E5, G5]
    for i, n in enumerate(arp):
        add_note(ev, 0, i * 0.16, 0.9, n, 86 + i * 2)
    add_note(ev, 2, 0.0, 0.6, C4, 84)
    add_note(ev, 2, 0.48, 0.6, G4, 88)
    add_note(ev, 2, 0.96, 1.1, C5, 96)
    add_note(ev, 1, 1.12, 1.2, G5, 90)
    add_note(ev, 1, 1.12, 1.2, C5, 84)
    render_midi_to_ogg(ev, 132, 3.6, OUT_DIR / "letter_complete.ogg", -6.0)

    # 7. page_turn.ogg: Soft storybook page flip (harp brush + soft marimba)
    ev = [(0, 1, prog(0, HARP)), (0, 2, cc(0, 91, 40))]
    for i, n in enumerate([C4, E4, G4, C5]):
        add_note(ev, 0, i * 0.06, 0.35, n, 62 + i * 4)
    render_midi_to_ogg(ev, 120, 1.3, OUT_DIR / "page_turn.ogg", -8.0)

    # 8. bubble_pop.ogg: Crisp warm celesta + marimba bubble pop
    ev = [(0, 1, prog(0, MARIMBA)), (0, 1, prog(1, CELESTA))]
    add_note(ev, 0, 0.0, 0.20, G5, 88)
    add_note(ev, 1, 0.04, 0.25, C6, 78)
    render_midi_to_ogg(ev, 140, 1.0, OUT_DIR / "bubble_pop.ogg", -6.5)

    # 9. bgm_playroom.ogg: Seamless 8-bar (32-beat) calm C Major Pentatonic playroom lullaby
    # Rendered for 64 beats (2 passes) and sliced at exact [32 : 64] beats for zero-click loop!
    bpm = 96.0
    ev = [
        (0, 1, prog(0, MARIMBA)), (0, 2, cc(0, 91, 48)), (0, 3, cc(0, 10, 44)),
        (0, 1, prog(1, HARP)), (0, 2, cc(1, 91, 56)), (0, 3, cc(1, 10, 84)),
        (0, 1, prog(2, CELESTA)), (0, 2, cc(2, 91, 52)), (0, 3, cc(2, 10, 64)),
    ]
    bass_pattern = [
        (0, C3), (2, G3), (4, C3), (6, G3),
        (8, A3), (10, E3), (12, G3), (14, D3),
        (16, C3), (18, G3), (20, A3), (22, E3),
        (24, D3), (26, G3), (28, C3), (30, G3),
    ]
    melody_pattern = [
        (0.0, E4, 1.0), (1.0, G4, 1.0), (2.0, A4, 1.5), (3.5, G4, 0.5),
        (4.0, E4, 1.0), (5.0, D4, 1.0), (6.0, C4, 1.8),
        (8.0, C5, 1.0), (9.0, A4, 1.0), (10.0, G4, 1.5), (11.5, E4, 0.5),
        (12.0, D4, 1.0), (13.0, E4, 1.0), (14.0, G4, 1.8),
        (16.0, E4, 1.0), (17.0, G4, 1.0), (18.0, C5, 1.5), (19.5, A4, 0.5),
        (20.0, G4, 1.0), (21.0, E4, 1.0), (22.0, A4, 1.8),
        (24.0, G4, 1.0), (25.0, E4, 1.0), (26.0, D4, 1.0), (27.0, E4, 1.0),
        (28.0, C4, 2.5),
    ]
    harp_pattern = [
        (0.5, G4), (2.5, C5), (4.5, G4), (6.5, E4),
        (8.5, E4), (10.5, C5), (12.5, G4), (14.5, D4),
        (16.5, G4), (18.5, E5), (20.5, C5), (22.5, G4),
        (24.5, A4), (26.5, G4), (28.5, E4), (30.5, G4),
    ]
    for pass_idx in range(2):
        off = pass_idx * 32.0
        for b, n in bass_pattern:
            add_note(ev, 0, off + b, 1.4, n, 64)
        for b, n, d in melody_pattern:
            add_note(ev, 2, off + b, d * 0.9, n, 62)
        for b, n in harp_pattern:
            add_note(ev, 1, off + b, 1.6, n, 52)

    render_midi_to_ogg(ev, bpm, 66.0, OUT_DIR / "bgm_playroom.ogg", -11.0, loop_slice_beats=32.0)
    print("Rendered all 9 studio FluidSynth SFX & seamless playroom BGM clips cleanly.")


if __name__ == "__main__":
    build_sfx()
