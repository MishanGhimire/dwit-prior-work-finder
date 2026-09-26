"""Topic + filters -> Pinecone chunks -> ranked projects, hydrated from MySQL.

Only rank order leaves this module. Vector scores are not a plagiarism measure and never reach the UI or prompt.
"""
from functools import lru_cache

from app.archive import by_id, projects
from app.config import PINECONE_NAMESPACE


@lru_cache(maxsize=1)
def _index():
    from app.ingest import index
    return index()


def pinecone_filter(year_from=None, year_to=None, type=None, stream=None):
    """Pinecone metadata filter. type/stream match by substring ("final", "bca") against known values."""
    f = {}
    if year_from or year_to:
        f["year"] = {k: v for k, v in (("$gte", year_from), ("$lte", year_to)) if v}
    for field, text in (("type", type), ("stream", stream)):
        if text:
            f[field] = {"$in": sorted({p[field] for p in projects() if text.lower() in p[field].lower()}) or [text]}
    return f or None


def group(hits, k):
    """Project ids in order of their best chunk."""
    return list(dict.fromkeys(h["fields"]["project_id"] for h in hits))[:k]


def retrieve(topic, k=10, **filters):
    q = {"inputs": {"text": topic}, "top_k": 40}
    if f := pinecone_filter(**filters):
        q["filter"] = f
    res = _index().search(namespace=PINECONE_NAMESPACE, query=q, fields=["project_id"])
    return [by_id()[int(i)] for i in group(res["result"]["hits"], k)]
