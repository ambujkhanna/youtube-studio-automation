"""Responsive word-timed caption grouping for vertical video.

Kept pure so layout rules can be unit-tested without importing the media encoder.
"""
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


def caption_chunks(words, max_words=3, max_chars=18, max_lines=2):
    """Group timed words without producing a caption wider than the safe area."""
    chunks = []
    current = []
    for word in words:
        candidate = current + [word]
        if current and (len(candidate) > max_words or
                        len(caption_lines([w[0] for w in candidate], max_chars)) > max_lines):
            chunks.append(current)
            current = [word]
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks


def caption_font_size(words, max_chars=18):
    """Reduce size for unusually long tokens while keeping ordinary captions bold."""
    longest = max((len(word) for word in words), default=0)
    if longest <= 12:
        return 72
    if longest <= max_chars:
        return 66
    if longest <= 24:
        return 60
    return 54
