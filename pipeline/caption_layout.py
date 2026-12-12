"""Responsive word-timed caption grouping for vertical video.

Keeps the reference treatment: large uppercase words, strong outline and a
high-contrast active-word highlight. Pure helpers are tested without FFmpeg.
"""
def caption_lines(words, max_chars=18):
    """Split a short word group into balanced, readable lines."""
    rows=[]; current=[]
    for word in words:
        candidate=current+[word]
        if current and len(" ".join(candidate))>max_chars:
            rows.append(current); current=[word]
        else:
            current=candidate
    if current: rows.append(current)
    return rows


def caption_chunks(words,max_words=3,max_chars=18,max_lines=2):
    """Group timed words without producing a caption wider than the safe area."""
    chunks=[]; current=[]
    for word in words:
        candidate=current+[word]
        if current and (len(candidate)>max_words or
                        len(caption_lines([w[0] for w in candidate],max_chars))>max_lines):
            chunks.append(current); current=[word]
        else:
            current=candidate
    if current: chunks.append(current)
    return chunks


def caption_font_size(words,max_chars=18):
    """Keep short phrases bold and large; reduce only for long technical tokens."""
    longest=max((len(word) for word in words),default=0)
    if longest<=10: return 96
    if longest<=14: return 88
    if longest<=18: return 78
    if longest<=24: return 72
    return 64
