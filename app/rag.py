"""Retriever: split fact sheets into sections, embed them, find the closest sections for a question."""
import json
import numpy as np
from openai import OpenAI
from .config import EMBED_MODEL, FACT_DIR, INDEX_FILE, TOP_K

_client = None


def client():
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def load_chunks():
    """One chunk per '## ' section, id = file#section number."""
    chunks = []
    for path in sorted(FACT_DIR.glob("*.md")):
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        for part in path.read_text(encoding="utf-8").split("\n## ")[1:]:
            head, _, body = part.partition("\n")
            num = head.split(".")[0].strip()
            chunks.append({"id": f"{path.name}#{num}", "title": f"{title} - {head.strip()}", "text": body.strip()})
    return chunks


def embed(texts):
    res = client().embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in res.data]


def build_index():
    chunks = load_chunks()
    vecs = embed([c["title"] + "\n" + c["text"] for c in chunks])
    for c, v in zip(chunks, vecs):
        c["vec"] = v
    INDEX_FILE.write_text(json.dumps(chunks), encoding="utf-8")
    return chunks


_index = None


def index():
    global _index
    if _index is None:
        _index = json.loads(INDEX_FILE.read_text(encoding="utf-8")) if INDEX_FILE.exists() else build_index()
    return _index


def retrieve(question, k=TOP_K):
    chunks = index()
    q = np.array(embed([question])[0])
    m = np.array([c["vec"] for c in chunks])
    scores = m @ q / (np.linalg.norm(m, axis=1) * np.linalg.norm(q))
    best = np.argsort(-scores)[:k]
    return [{"id": chunks[i]["id"], "title": chunks[i]["title"], "text": chunks[i]["text"], "score": round(float(scores[i]), 3)} for i in best]
