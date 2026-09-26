"""Run skill-creator's description-optimization loop on Windows.

skill-creator's run_eval reads `claude -p` output with select(), which Windows
pipes don't support, and it counts any non-Skill first tool call as "not
triggered". On this machine, SessionStart hooks make Claude call ToolSearch and
codebase-memory tools first, so those calls are skipped here. Each worker also
gets its own temp folder, because parallel sessions sharing one .claude/commands
pick up each other's candidate copies. Everything else is skill-creator's own
run_loop.

Run it from a folder with its own .claude/ (outside D:\\RAG), so the installed
copy of the skill doesn't compete with the candidate description:

  python win_trigger.py --eval-set trigger_eval.json --skill-path <skill> --model claude-opus-5-5 ...
"""
import json
import os
import queue
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from pathlib import Path

SKILL_CREATOR = Path(r"C:\Users\Dell\.claude\skills\synced\3936c543-004b-4798-810c-534dd3d0f79a_20a9d854-e88a-4eb5-ba63-d0cb013dff5b\skill-creator")
sys.path.insert(0, str(SKILL_CREATOR))
import scripts.run_eval as run_eval_module  # noqa: E402
from scripts import run_loop  # noqa: E402

PREAMBLE = ("ToolSearch", "mcp__codebase-memory-mcp__")  # setup calls the user's hooks ask for


def run_single_query(query, skill_name, skill_description, timeout, project_root, model=None):
    """True if Claude invokes the candidate skill before doing anything else substantive."""
    # One folder per worker process: parallel sessions sharing one .claude/commands see each
    # other's temporary copies and often call the wrong one, which scores as a miss.
    project_root = Path(tempfile.gettempdir()) / f"pwr-trigger-w{os.getpid()}"
    clean_name = f"{skill_name}-skill-{uuid.uuid4().hex[:8]}"
    command_file = Path(project_root) / ".claude" / "commands" / f"{clean_name}.md"
    try:
        command_file.parent.mkdir(parents=True, exist_ok=True)
        indented = "\n  ".join(skill_description.split("\n"))
        command_file.write_text(f"---\ndescription: |\n  {indented}\n---\n\n# {skill_name}\n\n"
                                f"This skill handles: {skill_description}\n", encoding="utf-8")
        cmd = ["claude", "-p", query, "--output-format", "stream-json", "--verbose", "--include-partial-messages"]
        if model:
            cmd += ["--model", model]
        env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd=project_root, env=env)
        lines = queue.Queue()

        def pump():
            for raw in proc.stdout:
                lines.put(raw)
            lines.put(None)

        threading.Thread(target=pump, daemon=True).start()
        deadline = time.time() + timeout
        pending, args, saw_tool = None, "", False
        try:
            while time.time() < deadline:
                try:
                    raw = lines.get(timeout=1)
                except queue.Empty:
                    continue
                if raw is None:
                    return False
                try:
                    ev = json.loads(raw)
                except ValueError:
                    continue
                if ev.get("type") == "result":
                    return False
                if ev.get("type") != "stream_event":
                    continue
                se = ev.get("event", {})
                kind = se.get("type")
                if kind == "message_start":
                    saw_tool = False
                elif kind == "message_stop" and not saw_tool:
                    return False  # answered in plain text, no skill
                elif kind == "content_block_start" and se.get("content_block", {}).get("type") == "tool_use":
                    saw_tool = True
                    name = se["content_block"].get("name", "")
                    if name.startswith(PREAMBLE):
                        continue
                    if name not in ("Skill", "Read"):
                        return False  # started working without the skill
                    pending, args = name, ""
                elif kind == "content_block_delta" and pending:
                    args += se.get("delta", {}).get("partial_json", "")
                    if clean_name in args:
                        return True
                elif kind == "content_block_stop" and pending:
                    if clean_name in args:
                        return True
                    if pending == "Read":
                        return False  # read some other file first
                    pending = None  # loaded a different skill; keep watching
            return False
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
    finally:
        command_file.unlink(missing_ok=True)


run_eval_module.run_single_query = run_single_query

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--smoke":
        # python win_trigger.py --smoke <skill-path> <model> "<query>"...
        from scripts.utils import parse_skill_md
        name, description, _ = parse_skill_md(Path(sys.argv[2]))
        for q in sys.argv[4:]:
            t = time.time()
            hit = run_single_query(q, name, description, 150, os.getcwd(), sys.argv[3])
            print(f"{'TRIGGERED' if hit else 'not triggered'} ({time.time() - t:.0f}s): {q[:70]}")
    else:
        run_loop.main()
