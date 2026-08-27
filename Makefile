.PHONY: sync test lint fmt notebooks clean help

help:
	@grep -E '^[a-z-]+:.*?##' $(MAKEFILE_LIST) | sed 's/:.*##/\t/'

sync:  ## Instala el entorno con todos los extras
	uv sync --extra boosting --extra explain --extra llm --group dev

test:  ## Tests rápidos
	uv run pytest -q

test-all:  ## Tests + notebooks 00-04 de punta a punta
	uv run pytest -q
	uv run pytest --nbmake notebooks/0[0-4]*.ipynb

lint:  ## Ruff
	uv run ruff check .
	uv run ruff format --check .

fmt:  ## Autoformatea
	uv run ruff check --fix .
	uv run ruff format .

notebooks:  ## Reejecuta los 6 notebooks en orden y regenera models/
	@for f in notebooks/0*.ipynb; do \
		echo "→ $$f"; \
		uv run jupyter nbconvert --to notebook --execute --inplace $$f || exit 1; \
	done

requirements.txt: pyproject.toml uv.lock  ## Regenera requirements.txt (Colab)
	@echo "# GENERADO por 'make requirements.txt' — no editar a mano" > $@
	uv export --no-hashes --no-emit-project \
		--extra boosting --extra explain --extra llm >> $@

clean:  ## Borra artefactos regenerables
	rm -rf models/ .pytest_cache/ .ruff_cache/
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
