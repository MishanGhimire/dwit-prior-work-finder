import os
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.archive import by_id, projects, query
from app.config import OLLAMA_BASE_URL
from app.generate import generate
from app.retrieve import retrieve

app = FastAPI(title="DWIT prior-work RAG")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class Filters(BaseModel):
    year_from: Optional[int] = None
    year_to: Optional[int] = None
    type: Optional[str] = None
    stream: Optional[str] = None


class Ask(BaseModel):
    topic: str = Field(min_length=10, max_length=4000)
    filters: Filters = Filters()
    model: Literal["ollama", "claude"] = "ollama"
    k: int = Field(10, ge=1, le=20)


def source(p, rank=None):
    """Public view of a project: names only, never emails or roll numbers."""
    keys = ("id", "title", "year", "type", "stream", "semester", "authors", "tags", "abstract", "duplicates")
    return {**{k: p[k] for k in keys}, **({"rank": rank} if rank else {})}


def searched(f: Filters):
    rows = projects()
    years = [p["year"] for p in rows]
    note = f"{len({p['canonical_id'] for p in rows})} archived projects, {min(years)}-{max(years)}"
    active = {k: v for k, v in f.model_dump().items() if v}
    return note + (f", filters {active}" if active else "")


# ponytail: one local report at a time. Ollama on CPU runs requests one after another, and a report keeps
# running after the browser leaves, so extra clicks silently queued 10-minute jobs. Needs a job queue for many users.
local_busy = threading.Lock()


def run(req: Ask, rows, model):
    if model == "ollama" and not local_busy.acquire(blocking=False):
        raise HTTPException(503, "The local model is still writing another report. Try again when it finishes "
                                 "(a report takes several minutes on this computer).")
    try:
        return generate(req.topic, rows, model, searched(req.filters))
    except Exception as e:  # missing key, model not pulled, provider outage: report which model failed
        raise HTTPException(502, f"{model} generation failed: {e}")
    finally:
        if model == "ollama":
            local_busy.release()


def get_rows(topic, f: Filters, k):
    try:
        return retrieve(topic, k, **f.model_dump())
    except Exception as e:
        raise HTTPException(502, f"retrieval failed: {e}")


@app.get("/api/health")
def health():
    out = {}
    for name, probe in (("db", lambda: query("SELECT 1")),
                        ("pinecone", lambda: retrieve("health check", 1)),
                        ("ollama", lambda: urllib.request.urlopen(OLLAMA_BASE_URL + "/api/tags", timeout=3))):
        try:
            probe()
            out[name] = "ok"
        except Exception as e:
            out[name] = f"error: {e}"[:200]
    return out


@app.get("/api/facets")
def facets():
    rows = projects()
    return {"types": sorted({p["type"] for p in rows}), "streams": sorted({p["stream"] for p in rows}),
            "years": [min(p["year"] for p in rows), max(p["year"] for p in rows)], "models": models()}


def models():
    """The local model always; Claude only when a key is configured."""
    return ["ollama"] + (["claude"] if os.getenv("ANTHROPIC_API_KEY") else [])


@app.get("/api/search")
def search(q: str, year_from: Optional[int] = None, year_to: Optional[int] = None,
           type: Optional[str] = None, stream: Optional[str] = None, k: int = 10):
    f = Filters(year_from=year_from, year_to=year_to, type=type, stream=stream)
    return [source(p, i) for i, p in enumerate(get_rows(q, f, min(k, 20)), 1)]


@app.post("/api/analyze")
def analyze(req: Ask):
    rows = get_rows(req.topic, req.filters, req.k)
    return {"model": req.model, **run(req, rows, req.model), "sources": [source(p, i) for i, p in enumerate(rows, 1)]}


@app.post("/api/compare")
def compare(req: Ask):
    """One retrieval, both models on the same context."""
    rows = get_rows(req.topic, req.filters, req.k)
    def one(model):  # one model failing (e.g. no API key) still returns the other's report
        try:
            return run(req, rows, model)
        except HTTPException as e:
            return {"error": e.detail}

    with ThreadPoolExecutor(2) as ex:
        claude, local = ex.map(one, ["claude", "ollama"])
    return {"claude": claude, "ollama": local, "sources": [source(p, i) for i, p in enumerate(rows, 1)]}


@app.get("/api/projects/{pid}")
def project(pid: int):
    if pid not in by_id():
        raise HTTPException(404, "not in the archive")
    return source(by_id()[pid])
