# DWIT prior-work RAG. Backend runs in Docker; the Next.js frontend runs on the host.
EXEC = docker compose exec api

.PHONY: up down logs db-reset ingest pull-model test eval fe-install fe-dev fe-build dev

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f api

db-reset:  ## drop the db volume and reimport the dump
	docker compose rm -sf db
	docker volume rm -f rag_db
	docker compose up -d

ingest:
	$(EXEC) python -m app.ingest

pull-model:
	docker compose exec ollama ollama pull $${OLLAMA_MODEL:-qwen2.5:3b}

test:
	$(EXEC) python -m tests.test_rag
	$(EXEC) python -m tests.test_db
	python .claude/skills/prior-work-report/scripts/test_search_projects.py

eval:
	$(EXEC) python -m eval.run

fe-install:
	cd frontend && npm install

fe-dev:
	cd frontend && npm run dev

fe-build:
	cd frontend && npm run build

dev: up fe-dev
