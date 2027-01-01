
"""Responsive, width-aware ASS caption layout for vertical and widescreen video.

Combines:
- Responsive caption grouping and balanced line layout.
- Character-width and font-relative width protection.
- Safe wrapping of long technical compounds.
- Adaptive font sizing for short-form captions.
- Widescreen ASS caption styling.

Pure helpers are tested without FFmpeg/libass.
"""

import re


_NARROW = set(" ilI.,:;!'|")
_WIDE = set("MW@%&")


def text_units(value):
    """Conservative approximate width in em units for a bold sans font."""
    total = 0.0

    for ch in str(value):
        if ch in _NARROW:
            total += 0.34
        elif ch in _WIDE:
            total += 0.92
        elif ch.isupper() or ch.isdigit():
            total += 0.68
        else:
            total += 0.56

    return total


def ass_safe_word(value, max_units=13.5):
    """Return an ASS-safe token, breaking oversized compounds safely."""
    token = str(value)

    if text_units(token) <= max_units:
        return token

    # Prefer semantic boundaries in hyphenated technical terms.
    pieces = re.split(r"(-)", token)

    if len(pieces) > 1:
        rows = []
        current = ""

        for piece in pieces:
            candidate = current + piece

            if current and text_units(candidate) > max_units:
                rows.append(current)
                current = piece
            else:
                current = candidate

        if current:
            rows.append(current)

        if len(rows) > 1 and all(
            text_units(row) <= max_units for row in rows
        ):
            return r"\N".join(rows)

    # Last resort for unusually long unhyphenated identifiers.
    rows = []
    current = ""

    for ch in token:
        if current and text_units(current + ch) > max_units:
            rows.append(current)
            current = ch
        else:
            current += ch

    if current:
        rows.append(current)

    return r"\N".join(rows)


def caption_lines(words, max_chars=18):
    """Split a short word group into balanced, readable lines."""
    rows = []
    current = []

    for word in words:
        candidate = current + [word]

        if current and len(" ".join(candidate)) > max_chars:
            rows.append(current)
            current = [word]
        else:
            current = candidate

    if current:
        rows.append(current)

    return rows


def caption_chunks(
    words,
    max_words=3,
    max_chars=18,
    max_lines=2,
    max_units=18.0,
):
    """Group timed words within word, character, line and width limits.

    max_chars/max_lines preserve the responsive caption interface.
    max_units adds main's font-relative width constraint.
    """
    chunks = []
    current = []
    width = 0.0

    for word in words:
        token = str(word[0])
        units = min(text_units(token), max_units)
        extra = units + (0.65 if current else 0.0)

        candidate = current + [word]
        candidate_text = [str(item[0]) for item in candidate]

        exceeds_limits = (
            len(candidate) > max_words
            or len(caption_lines(candidate_text, max_chars)) > max_lines
            or width + extra > max_units
        )

        if current and exceeds_limits:
            chunks.append(current)
            current = []
            width = 0.0
            extra = units

        current.append(word)
        width += extra

        if len(current) >= max_words:
            chunks.append(current)
            current = []
            width = 0.0

    if current:
        chunks.append(current)

    return chunks


def caption_font_size(words, max_chars=18):
    """Keep short phrases bold and large; reduce for long technical tokens."""
    longest = max(
        (len(str(word)) for word in words),
        default=0,
    )

    if longest <= 10:
        return 108

    if longest <= 14:
        return 100

    if longest <= 18:
        return 90

    if longest <= 24:
        return 82

    return 74


def long_form_ass_styles(lines):
    """Apply widescreen caption geometry while leaving other styles intact."""
    result = []

    for line in lines:
        if line.startswith("Style: Cap,"):
            fields = line.split(",")

            if len(fields) >= 23:
                fields[2] = "58"    # Fontsize
                fields[16] = "3"    # Outline
                fields[17] = "2"    # Shadow
                fields[19] = "40"   # MarginL
                fields[20] = "800"  # MarginR: reserve right-side board area
                fields[21] = "24"   # MarginV

                line = ",".join(fields)

        result.append(line)

    return result


def long_form_caption_position(width=1920, height=1080):
    """Anchor widescreen captions below the left-side teaching board."""
    return r"{\an2\pos(%d,%d)}" % (width // 4 + 60, height - 50)


def hook_kicker_enabled(long_form):
    """Avoid a redundant kicker colliding with the widescreen hook headline."""
    return not long_form

# Keep portrait word captions below the Dad–Teen artwork while retaining
# a conservative bottom safe area for mobile platform controls.
SHORT_CAPTION_MARGIN_V = 220


def short_form_ass_style():
    """Return the portrait caption style with a lower, safer caption band."""
    return (
        "Style: Cap,Poppins,96,&H00FFFFFF,&H00FFFFFF,"
        "&H00000000,&H64000000,1,0,0,0,100,100,0,0,"
        f"1,7,3,2,64,64,{SHORT_CAPTION_MARGIN_V},1"
    )
