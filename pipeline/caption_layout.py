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
    if longest<=10: return 108
    if longest<=14: return 100
    if longest<=18: return 90
    if longest<=24: return 82
    return 74


def long_form_ass_styles(lines):
    """Apply the 16:9 caption geometry to ASS Cap styles; leave other styles intact."""
    result = []
    for line in lines:
        if line.startswith("Style: Cap,"):
            fields = line.split(",")
            if len(fields) >= 23:
                fields[2] = "58"   # Fontsize
                fields[16] = "3"   # Outline
                fields[17] = "2"   # Shadow
                fields[19] = "40"  # MarginL
                fields[20] = "800" # MarginR: reserve right-side board area
                fields[21] = "24"  # MarginV
                line = ",".join(fields)
        result.append(line)
    return result
