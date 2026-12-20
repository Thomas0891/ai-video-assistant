"""AI Video Assistant — transcript summary + Q&A demo.

Works on a transcript (paste text, .srt or .vtt). A production version
adds speech-to-text (e.g. Whisper) before this same pipeline; summary is
extractive (TF-scored sentences) and Q&A retrieves the most relevant
timestamped chunk, so answers stay grounded in the video.
"""
from __future__ import annotations
import math, re
from collections import Counter

STOP = set("the a an and or of to in is are for on with as by at from this that it be you we".split())
def _stem(x):
    for p in ("evalu","summar","transcri","recogn","classif"):
        if x.startswith(p): return p
    return x[:-1] if x.endswith("s") and len(x)>4 else x[:-3] if x.endswith("ing") and len(x)>6 else x[:-2] if x.endswith("ed") and len(x)>5 else x
def tokens(t): return [_stem(x) for x in re.findall(r"[a-z0-9]+", t.lower()) if x not in STOP and len(x) > 2]
def sentences(text): return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if len(s.strip()) > 15]

def parse_transcript(raw):
    """Return [{start, text}] from SRT/VTT/plain text."""
    chunks, current_time, buf = [], "00:00", []
    for line in raw.splitlines():
        line = line.strip()
        m = re.match(r"(\d{2}:\d{2}:\d{2})[.,]\d+\s*-->", line)
        if m:
            if buf: chunks.append({"start": current_time, "text": " ".join(buf)}); buf = []
            current_time = m.group(1)[3:]  # mm:ss
            continue
        if not line or line.isdigit() or line.upper().startswith("WEBVTT"): continue
        buf.append(re.sub(r"<[^>]+>", "", line))
    if buf: chunks.append({"start": current_time, "text": " ".join(buf)})
    if not chunks and raw.strip():
        chunks = [{"start": "00:00", "text": raw.strip()}]
    return chunks

def summarise(text, max_sentences=3):
    sents = sentences(text)
    if len(sents) <= max_sentences: return sents
    freq = Counter(tokens(text))
    scored = [(sum(freq[t] for t in set(tokens(s)))/max(len(tokens(s)),1), i, s) for i, s in enumerate(sents)]
    top = sorted(sorted(scored, reverse=True)[:max_sentences], key=lambda x: x[1])
    return [s for _, _, s in top]

def key_points(text, n=6):
    return [t for t, _ in Counter(tokens(text)).most_common(n)]

def answer_question(question, chunks):
    q = set(tokens(question))
    if not q or not chunks: return {"answer": "No transcript loaded.", "timestamp": None, "confidence": 0}
    best, best_score = None, 0
    for c in chunks:
        overlap = len(q & set(tokens(c["text"])))
        score = overlap / math.sqrt(max(len(tokens(c["text"])), 1))
        if score > best_score: best, best_score = c, score
    if best is None or best_score == 0:
        return {"answer": "This topic is not covered in the transcript.", "timestamp": None, "confidence": 0}
    return {"answer": best["text"], "timestamp": best["start"], "confidence": round(min(best_score,1),3)}

def analyse(raw_transcript):
    chunks = parse_transcript(raw_transcript)
    full = " ".join(c["text"] for c in chunks)
    return {"chunks": chunks, "summary": summarise(full), "key_points": key_points(full),
            "word_count": len(full.split()), "reading_minutes": round(len(full.split())/180, 1)}

SAMPLE = """00:00:01,000 --> 00:00:08,000
Machine learning models learn patterns from data. Training data quality decides model quality.
00:00:09,000 --> 00:00:16,000
Evaluation uses precision, recall and F1 score on held out test data. Accuracy alone can mislead on imbalanced datasets.
00:00:17,000 --> 00:00:24,000
Computer vision uses convolutional neural networks for images. Transfer learning speeds up training with pretrained models.
00:00:25,000 --> 00:00:32,000
Large language models summarise text and answer questions. Retrieval augmented generation grounds answers in documents."""

if __name__ == "__main__":
    result = analyse(SAMPLE)
    print(result["summary"]); print(answer_question("How is a model evaluated?", result["chunks"]))
