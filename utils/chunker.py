def chunk_text(text, max_chars=1200, overlap=200):
    words = text.split()
    chunks, cur, cur_len = [], [], 0
    for w in words:
        cur.append(w)
        cur_len += len(w) + 1
        if cur_len > max_chars:
            chunks.append(" ".join(cur))
            cur = cur[-overlap:] if overlap else []
            cur_len = sum(len(x) + 1 for x in cur)
    if cur:
        chunks.append(" ".join(cur))
    return chunks
