from __future__ import annotations

import hashlib
import re

import numpy as np


_TOKEN_RE = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    return _TOKEN_RE.findall(text.lower())


def embed_text(text: str, *, dim: int = 384) -> list[float]:
    # Lightweight hashing embedding (SimHash-style) for RAG retrieval.
    # Pros: pure Python + numpy, no large ML dependencies.
    # Cons: lower semantic quality than transformer embeddings.
    v = np.zeros((dim,), dtype=np.float32)

    toks = _tokens(text)
    if not toks:
        return v.tolist()

    for t in toks:
        h = hashlib.sha256(t.encode("utf-8")).digest()
        idx = int.from_bytes(h[:4], "big") % dim
        sign = 1.0 if (h[4] & 1) == 1 else -1.0
        v[idx] += sign

    # L2 normalize
    norm = float(np.linalg.norm(v))
    if norm > 0:
        v /= norm

    return v.astype(float).tolist()
