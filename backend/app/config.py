import os

MYSQL = dict(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "rag"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DATABASE", "projecthub"),
)
PINECONE_INDEX = os.getenv("PINECONE_INDEX", "dwit-projects")
PINECONE_NAMESPACE = "abstracts"
EMBED_MODEL = "llama-text-embed-v2"
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-opus-5")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
# The prior-work-report skill: its report format, grounding checker and BM25 baseline are reused as-is.
SKILL_DIR = os.getenv("SKILL_DIR", os.path.join(os.path.dirname(__file__), "../../.claude/skills/prior-work-report"))
DUMP_PATH = os.getenv("DUMP_PATH", os.path.join(os.path.dirname(__file__), "../../sql/projecthub26maydump.sql"))
