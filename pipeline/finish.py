
"""Mix audio (dialogue + original music bed + SFX), build word-highlight captions, encode MP4.

Usage: python finish.py <frames_dir> <fps_of_frames> <out.mp4>
"""

import json
import os
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

from caption_layout import (  # Keep widescreen headline and caption safe areas explicit.
    ass_safe_word,
    caption_chunks,
    caption_font_size,
    caption_lines,
    long_form_ass_styles,
    long_form_caption_position,
    hook_kicker_enabled,
)


HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "build")

frames, ffps, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]

T = json.load(open(os.path.join(B, "timing.json"), encoding="utf-8"))
SH = json.load(open(os.path.join(B, "shots.json"), encoding="utf-8"))

SR = 48000
DUR = T["duration"]
N = int(DUR * SR)

rng = np.random.default_rng(3)


# ------------------------------------------------------------------
# Dialogue
# ------------------------------------------------------------------

d, sr = sf.read(os.path.join(B, "dialogue.wav"))

d = np.interp(
    np.arange(N) / SR,
    np.arange(d.size) / sr,
    d,
)


# ------------------------------------------------------------------
# Original music bed
# ------------------------------------------------------------------

from music import make_music

t = np.arange(N) / SR

_ep = os.environ.get("EPISODE")

SEED = (
    json.load(open(_ep, encoding="utf-8"))["id"]
    if _ep and os.path.exists(_ep)
    else T["lines"][0]["text"]
)

music = make_music(DUR, SEED, SR)[:N]
music = np.pad(music, (0, N - music.size))

# Fade in/out and duck under speech.
fade = (
    np.minimum(1, t / 1.0)
    * np.minimum(1, (DUR - t) / 1.2)
)

duck = np.ones(N)

for ln in T["lines"]:
    a = int((ln["start"] - 0.15) * SR)
    b = int((ln["end"] + 0.15) * SR)

    duck[max(0, a):min(N, b)] = 0.35

k = int(0.12 * SR)
duck = np.convolve(
    duck,
    np.ones(k) / k,
    mode="same",
)

music *= fade * duck * 0.55


# ------------------------------------------------------------------
# Sound effects
# ------------------------------------------------------------------

sfx = np.zeros(N, dtype=np.float32)


def add_sfx(start, samples):
    """Add an effect safely, clipping it to the output audio boundaries."""
    start = int(start)

    src_start = max(0, -start)
    dst_start = max(0, start)
    count = min(
        len(samples) - src_start,
        N - dst_start,
    )

    if count > 0:
        sfx[dst_start:dst_start + count] += samples[
            src_start:src_start + count
        ]


# Pops on holographic elements.
for p in SH.get("pops", []):
    s0 = int(p * SR)
    length = int(0.12 * SR)
    tt = np.arange(length) / SR

    blip = (
        np.sin(2 * np.pi * (500 + 900 * tt / 0.12) * tt)
        * np.exp(-tt * 35)
        * 0.16
    )

    add_sfx(s0, blip)


# Whooshes on cuts.
for tc, _ in SH["shots"][1:]:
    s0 = int((tc - 0.12) * SR)
    length = int(0.3 * SR)

    w = rng.standard_normal(length)
    w = np.convolve(
        w,
        np.ones(40) / 40,
        mode="same",
    )

    env = (
        np.sin(np.linspace(0, np.pi, length)) ** 2
        * 0.05
    )

    add_sfx(s0, w * env)


# ------------------------------------------------------------------
# Final audio mix
# ------------------------------------------------------------------

mix = d * 0.95 + music + sfx

mix = mix / max(
    1.0,
    np.abs(mix).max() / 0.95,
)

wav = os.path.join(B, "mix.wav")

sf.write(
    wav,
    np.stack([mix, mix], axis=1),
    SR,
)


# ------------------------------------------------------------------
# Captions: ASS, active-word highlighting
# ------------------------------------------------------------------

def ts(x):
    x = max(0, x)

    h = int(x // 3600)
    m = int(x % 3600 // 60)
    s = x % 60

    return f"{h}:{m:02d}:{s:05.2f}"


LONG = os.environ.get("FORMAT") == "long"

OUTW, OUTH = (
    (1920, 1080)
    if LONG
    else (1080, 1920)
)

WORD_SEP = " "


ass = [
    "[Script Info]",
    "ScriptType: v4.00+",
    f"PlayResX: {OUTW}",
    f"PlayResY: {OUTH}",
    "WrapStyle: 0",
    "",
    "[V4+ Styles]",
    (
        "Format: Name, Fontname, Fontsize, PrimaryColour, "
        "SecondaryColour, OutlineColour, BackColour, Bold, "
        "Italic, Underline, StrikeOut, ScaleX, ScaleY, "
        "Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding"
    ),

    # Preserve the feature-branch Poppins visual identity.
    (
        "Style: Cap,Poppins,96,&H00FFFFFF,&H00FFFFFF,"
        "&H00000000,&H64000000,1,0,0,0,100,100,0,0,"
        "1,7,3,2,64,64,300,1"
    ),

    (
        "Style: Who,Poppins,40,&H00FFFFFF,&H00FFFFFF,"
        "&H00000000,&H64000000,1,0,0,0,100,100,2,0,"
        "1,5,0,2,60,60,450,1"
    ),

    (
        "Style: Hook,Poppins ExtraBold,84,&H0037D6FF,"
        "&H0037D6FF,&H00402D1F,&H96000000,0,0,0,0,"
        "100,100,0,0,1,9,4,8,70,70,215,1"
    ),

    "",
    "[Events]",
    (
        "Format: Layer, Start, End, Style, Name, "
        "MarginL, MarginR, MarginV, Effect, Text"
    ),
]


# Widescreen captions reserve the right-side board area.
if LONG:
    ass = long_form_ass_styles(ass)


# Shared active-word highlight.
HL = {
    "DAD": "&H0000D6FF&",
    "TEEN": "&H0000D6FF&",
}

import theme as _TH

# Preserve theme-specific active-word colours when enabled.
if _TH.HL:
    HL = _TH.HL

    # Keep the hook readable across studio themes.
    ass = [
        line.replace(
            (
                "Style: Hook,Poppins ExtraBold,84,"
                "&H0037D6FF,&H0037D6FF,&H00402D1F,"
            ),
            (
                "Style: Hook,Poppins ExtraBold,84,"
                "&H00FFFFFF,&H00FFFFFF,&H00FF6B2F,"
            ),
        )
        for line in ass
    ]


# ------------------------------------------------------------------
# Caption generation
# ------------------------------------------------------------------

emphasis = {
    "RAG",
    "AI",
    "LLM",
    "VECTOR",
    "EMBEDDING",
    "RETRIEVAL",
    "CONTEXT",
    "CHUNK",
    "CHUNKS",
    "PROMPT",
    "MODEL",
    "AGENT",
}


for ln in T["lines"]:

    # Preserve AInation as a single brand token.
    words = []

    for w in ln["words"]:
        if (
            words
            and words[-1][0] == "AI"
            and w[0].lower().startswith("nation")
        ):
            words[-1] = [
                "AInation",
                words[-1][1],
                w[2],
            ]
        else:
            words.append(list(w))

    # Uppercase display text without changing the AInation brand.
    words = [
        [
            w[0] if w[0] == "AInation" else w[0].upper(),
            w[1],
            w[2],
        ]
        for w in words
    ]

    # Apply both feature-branch responsive limits and main's
    # font-relative width protection.
    chunks = caption_chunks(
        words,
        max_words=3,
        max_chars=18,
        max_lines=2,
        max_units=18.0,
    )

    for ci, ch in enumerate(chunks):

        c_end = (
            chunks[ci + 1][0][1]
            if ci + 1 < len(chunks)
            else ln["end"] + 0.25
        )

        token_text = [
            w[0]
            for w in ch
        ]

        rows = caption_lines(
            token_text,
            max_chars=18,
        )

        fs = caption_font_size(
            token_text,
            max_chars=18,
        )

        for wi, w in enumerate(ch):

            a = (
                w[1]
                if wi
                else (
                    ch[0][1]
                    if ci
                    else ch[0][1] - 0.05
                )
            )

            b = (
                ch[wi + 1][1]
                if wi + 1 < len(ch)
                else c_end
            )

            parts = []

            for wj, w2 in enumerate(ch):

                token = w2[0]

                # Preserve brand spelling; safely wrap oversized
                # technical tokens for ASS/libass rendering.
                txt = (
                    token
                    if token == "AInation"
                    else ass_safe_word(token)
                )

                key = re.sub(
                    r"[^A-Z0-9]",
                    "",
                    token.upper(),
                )

                if wj == wi:
                    parts.append(
                        "{\\fnPoppins ExtraBold"
                        + "\\c" + HL[ln["speaker"]]
                        + "\\fs" + str(fs + 8)
                        + "\\fscx112\\fscy112\\b1\\i1}"
                        + txt
                        + "{\\fnPoppins\\c&H00FFFFFF&"
                        + "\\fs" + str(fs)
                        + "\\fscx100\\fscy100\\b0\\i0}"
                    )

                elif key in emphasis:
                    parts.append(
                        "{\\fnPoppins ExtraBold"
                        + "\\c&H00D7A45A&"
                        + "\\fs" + str(fs + 3)
                        + "\\b1}"
                        + txt
                        + "{\\fnPoppins\\c&H00FFFFFF&"
                        + "\\fs" + str(fs)
                        + "\\b0}"
                    )

                else:
                    parts.append(txt)

            # Preserve responsive line grouping.
            rows_out = []
            cursor = 0

            for row in rows:
                rows_out.append(
                    WORD_SEP.join(
                        parts[cursor:cursor + len(row)]
                    )
                )

                cursor += len(row)

            caption_text = "\\N".join(rows_out)

            pop = (
                "{\\fad(40,0)}"
                if wi == 0
                else ""
            )

            pos = (long_form_caption_position(OUTW, OUTH) if LONG else "") + "{\\fs" + str(fs) + "}"

            ass.append(
                "Dialogue: 0,"
                + ts(a)
                + ","
                + ts(b)
                + ",Cap,,0,0,0,,"
                + pop
                + pos
                + caption_text
            )


# ------------------------------------------------------------------
# Opening hook: strong first 2.3 seconds
# ------------------------------------------------------------------

def _hook_text():
    try:
        ep_ = (
            json.load(open(_ep, encoding="utf-8"))
            if _ep and os.path.exists(_ep)
            else {}
        )
    except Exception:
        ep_ = {}

    h = ep_.get("hook")

    if not h:
        first = (
            T["lines"][0]["text"]
            if T["lines"]
            else ""
        ).strip()

        q = [
            sentence
            for sentence in re.split(
                r"(?<=[?!.])\s+",
                first,
            )
            if sentence.endswith("?")
        ]

        h = (
            q[-1]
            if q
            else ep_.get("cover_text") or ""
        )

        h = re.sub(
            r"^(mia|leo|dad|teen|hey)[, ]+",
            "",
            h,
            flags=re.I,
        ).strip()

    h = h.strip()

    if not h or len(h) > 60:
        return None

    return h[0].upper() + h[1:]


_hk = _hook_text()

if _hk:

    _pos = (
        "{\\an8\\pos(%d,%d)}"
        % (
            OUTW // 2,
            60 if LONG else 215,
        )
    )

    _hu = _hk.upper()

    if len(_hu) > 20:
        # Two balanced lines prevent long questions running
        # beyond the screen.
        _w = _hu.split()

        _best = min(
            range(1, len(_w)),
            key=lambda k: abs(
                len(" ".join(_w[:k]))
                - len(" ".join(_w[k:]))
            ),
        )

        _hu = (
            " ".join(_w[:_best])
            + "\\N"
            + " ".join(_w[_best:])
        )

    _fs = (
        84
        if len(_hk) <= 34
        else 70
    )

    if hook_kicker_enabled(LONG):
        tag_pos = "{\\an8\\pos(%d,%d)}" % (OUTW // 2, 135)
        ass.append(
            f"Dialogue: 2,{ts(0.0)},{ts(2.3)},Hook,,0,0,0,,{{\\fad(80,250)}}{tag_pos}{{\\fs30\\b1\\bord3\\shad1\\c&H00FFFFFF&\\3c&H00333333&}}TODAY'S QUESTION"
        )

    ass.append(
        f"Dialogue: 2,{ts(0.0)},{ts(2.3)},Hook,,0,0,0,,"
        f"{tag_pos}"
        "{\\fs30\\bord2\\shad3"
        "\\1c&H00FFFFFF&\\3c&H00202A44&"
        "\\4c&H90000000&\\fad(120,250)}"
        "TODAY'S QUESTION"
    )

    ass.append(
        f"Dialogue: 1,{ts(0.0)},{ts(2.3)},Hook,,0,0,0,,"
        f"{_pos}"
        f"{{\\fs{_fs}\\bord6\\shad6\\blur0.35"
        "\\3c&H00202A44&\\4c&H90000000&"
        "\\fad(0,300)"
        "\\t(0,180,\\fscx108\\fscy108)"
        "\\t(180,360,\\fscx100\\fscy100)}}"
        f"{_hu}"
    )


# Optional handwritten caption style.
if os.environ.get("DOODLE") == "1":
    ass = [
        line.replace(
            "Style: Cap,Poppins,96,",
            "Style: Cap,Patrick Hand,108,",
        )
        for line in ass
    ]


# Write ASS subtitle file.
assf = os.path.join(B, "captions.ass")

with open(assf, "w", encoding="utf-8") as f:
    f.write("\n".join(ass) + "\n")


# ------------------------------------------------------------------
# Encode final MP4
# ------------------------------------------------------------------

cmd = [
    "ffmpeg",
    "-y",
    "-loglevel",
    "error",
    "-framerate",
    str(ffps),
    "-pattern_type",
    "glob",
    "-i",
    os.path.join(frames, "f*.png"),
    "-i",
    wav,
    "-vf",
    (
        f"scale={OUTW}:{OUTH}:flags=lanczos,"
        f"fps=24,"
        f"ass={assf}:fontsdir="
        f"{os.path.join(os.path.dirname(HERE), 'fonts')}"
    ),
    "-c:v",
    "libx264",
    "-preset",
    "slow",
    "-crf",
    "18",
    "-pix_fmt",
    "yuv420p",
    "-profile:v",
    "high",
    "-c:a",
    "aac",
    "-b:a",
    "192k",
    "-movflags",
    "+faststart",
    "-shortest",
    out,
]

subprocess.run(cmd, check=True)

print("OK", out)
