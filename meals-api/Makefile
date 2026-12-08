-include .env
export

.PHONY: run test lint db-init

run:
	uvicorn app.main:app --reload --port 8000

test:
	python -m pytest

lint:
	ruff check --diff
	ruff check --fix --show-fixes

db-init:
	psql "$(DATABASE_URL)" -f schema.sql
