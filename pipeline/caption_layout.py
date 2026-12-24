"""Width-aware ASS caption token layout for vertical and widescreen video.

The layout uses conservative font-relative units so it can be tested without
FFmpeg/libass. ASS is allowed to wrap at ordinary spaces; long technical
compounds are broken at hyphens (or at a safe character boundary).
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
    """Return an ASS-safe token, inserting line breaks in oversized compounds."""
    token = str(value)
    if text_units(token) <= max_units:
        return token
    # Prefer semantic boundaries in technical hyphenated terms.
    pieces = re.split(r"(-)", token)
    if len(pieces) > 1:
        rows, current = [], ""
        for piece in pieces:
            candidate = current + piece
            if current and text_units(candidate) > max_units:
                rows.append(current)
                current = piece
            else:
                current = candidate
        if current:
            rows.append(current)
        if len(rows) > 1 and all(text_units(row) <= max_units for row in rows):
            return r"\N".join(rows)
    # Last resort for an unusually long unhyphenated identifier.
    rows, current = [], ""
    for ch in token:
        if current and text_units(current + ch) > max_units:
            rows.append(current)
            current = ch
        else:
            current += ch
    if current:
        rows.append(current)
    return r"\N".join(rows)


def caption_chunks(words, max_words=3, max_units=18.0):
    """Group timed word records into short, width-bounded caption phrases."""
    chunks, current, width = [], [], 0.0
    for word in words:
        token = str(word[0])
        units = min(text_units(token), max_units)
        extra = units + (0.65 if current else 0.0)
        if current and (len(current) >= max_words or width + extra > max_units):
            chunks.append(current)
            current, width = [], 0.0
            extra = units
        current.append(word)
        width += extra
        if len(current) >= max_words:
            chunks.append(current)
            current, width = [], 0.0
    if current:
        chunks.append(current)
    return chunks
