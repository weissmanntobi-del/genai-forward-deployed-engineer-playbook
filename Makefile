.PHONY: setup test lint validate audit demo full-demo evals release all

setup:
	python -m pip install -e '.[dev]'

test:
	python -m pytest -q

lint:
	python -m ruff check .

validate:
	python scripts/validate_content.py

audit:
	python scripts/quality_audit.py

demo:
	PYTHONPATH=src python scripts/run_demo.py

full-demo:
	PYTHONPATH=src python scripts/run_full_demo.py

evals:
	PYTHONPATH=src python scripts/run_evals.py

release: lint test audit validate evals full-demo

all: release
