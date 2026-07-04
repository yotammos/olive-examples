#!/usr/bin/env python3
"""Semantic search over a backlist catalog — Olive SDK demo.

Acquisitions workflow: an editor has a new pitch and wants to know what's
already in the catalog that reads similarly — for comps, for "readers also
liked", or to catch a submission that's basically a book you already publish.
One `client.embeddings()` call to embed the catalog, one to embed the query,
then plain cosine similarity — no vector database required for a catalog this
size.

    export OLIVE_API_KEY="olv_your_key_here"
    pip install -r requirements.txt

    python catalog_search.py
    python catalog_search.py "a cozy mystery set in a small coastal town"
"""

from __future__ import annotations

import math
import os
import sys

from olive import AuthError, JobError, OliveClient, RateLimitError

from catalog import CATALOG

DEFAULT_QUERY = "a baking cookbook that uses seasonal, local ingredients"
TOP_N = 3
# Pinned rather than left on the SDK default — noticeably better at matching
# genre/theme on short catalog descriptions like these.
EMBEDDING_MODEL = "baai/bge-small-en-v1.5"


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def main() -> int:
    query = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_QUERY

    api_key = os.environ.get("OLIVE_API_KEY")
    if not api_key:
        print("Set OLIVE_API_KEY first — see the customer portal's API Keys tab.",
              file=sys.stderr)
        return 1

    client = OliveClient(api_key=api_key)

    try:
        print(f"Embedding {len(CATALOG)} catalog entries and your query...\n",
              file=sys.stderr)

        descriptions = [book["description"] for book in CATALOG]
        catalog_vectors = client.embeddings(descriptions, model=EMBEDDING_MODEL)
        [query_vector] = client.embeddings([query], model=EMBEDDING_MODEL)

        scored = [
            (cosine_similarity(query_vector, vec), book)
            for vec, book in zip(catalog_vectors, CATALOG)
        ]
        scored.sort(key=lambda pair: pair[0], reverse=True)

        print(f"Query: \"{query}\"\n")
        print(f"── Top {TOP_N} matches ──────────────────────────────")
        for score, book in scored[:TOP_N]:
            print(f"{score:.3f}  {book['title']} — {book['author']} ({book['genre']})")
        return 0

    except AuthError:
        print("Auth failed — check that OLIVE_API_KEY is a valid, active key.",
              file=sys.stderr)
        return 1
    except RateLimitError as e:
        print(f"Rate limited — retry after {e.retry_after}s.", file=sys.stderr)
        return 1
    except JobError as e:
        print(f"Job failed: {e}", file=sys.stderr)
        return 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
