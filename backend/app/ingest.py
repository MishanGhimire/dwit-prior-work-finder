"""MySQL -> chunks -> Pinecone. Re-runnable: records upsert by id.

  python -m app.ingest
"""
import time

from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.archive import projects, title_only
from app.config import EMBED_MODEL, PINECONE_INDEX, PINECONE_NAMESPACE

split = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=150)


def chunks(rows):
    """One record per chunk of each canonical project; duplicate uploads are skipped."""
    out = []
    for p in rows:
        if p["id"] != p["canonical_id"]:
            continue
        head = p["title"] + (f"\nTags: {', '.join(p['tags'])}" if p["tags"] else "")
        body = "" if title_only(p) else p["abstract"]
        for n, piece in enumerate(split.split_text(body) or [""]):
            out.append({
                "_id": f"p{p['id']}#{n}",
                "chunk_text": f"{head}\n{piece}".strip(),
                "project_id": p["id"],
                "year": p["year"],
                "type": p["type"],
                "stream": p["stream"],
                "title": p["title"],
                "section": "abstract",
                "title_only": not body,
            })
    return out


def index():
    from pinecone import Pinecone  # reads PINECONE_API_KEY
    pc = Pinecone()
    if not pc.has_index(PINECONE_INDEX):
        pc.create_index_for_model(name=PINECONE_INDEX, cloud="aws", region="us-east-1",
                                  embed={"model": EMBED_MODEL, "field_map": {"text": "chunk_text"}})
    return pc.Index(PINECONE_INDEX)


def main():
    records = chunks(projects())
    idx = index()
    for i in range(0, len(records), 96):  # integrated-embedding upsert limit per request
        idx.upsert_records(namespace=PINECONE_NAMESPACE, records=records[i:i + 96])
    for _ in range(30):  # upserts are eventually consistent
        n = idx.describe_index_stats().namespaces.get(PINECONE_NAMESPACE)
        if n and n.vector_count >= len(records):
            break
        time.sleep(2)
    print(f"{len(records)} chunks from {len({r['project_id'] for r in records})} projects; "
          f"index holds {n.vector_count if n else 0} in '{PINECONE_NAMESPACE}'")


if __name__ == "__main__":
    main()
