.PHONY: help install run lint format clean

help:  ## Show available commands
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

install:  ## Install dependencies
	uv sync

demo:  ## Run the demo script
	uv run scripts/demo.py

run:  ## Run the ingestion pipeline
	cd scripts && uv run download_data.py
	cd scripts && uv run main_ingest_data.py

lint:  ## Check code with ruff
	uv run ruff check .

format:  ## Format code with ruff
	uv run ruff format .

clean:  ## Remove caches
	find . -name __pycache__ -not -path "./.venv/*" -prune -exec rm -rf {} +
	rm -rf .mypy_cache .ruff_cache
	rm -rf .venv/
