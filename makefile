.PHONY: help install test testq cov covq cov-report lint format fmt check fix type type-strict ci clean

help:
	@echo "Common commands:"
	@echo "  make install      Install deps (incl. dev)"
	@echo "  make test         Run tests"
	@echo "  make cov          Run tests w/ coverage + reports"
	@echo "  make lint         Lint (ruff)"
	@echo "  make format       Format (ruff)"
	@echo "  make check        Lint + tests"
	@echo "  make fix          Ruff autofix + format"
	@echo "  make clean        Remove caches + coverage artifacts"

install:
	poetry install

test:
	poetry run pytest

testq:
	poetry run pytest -q

cov:
	poetry run pytest --cov

covq:
	poetry run pytest -q --cov

cov-report:
	poetry run coverage report -m

lint:
	poetry run ruff check .

format fmt:
	poetry run ruff format .

check:
	make lint
	make test

fix:
	poetry run ruff check . --fix
	poetry run ruff format .

type:
	poetry run mypy src || true

type-strict:
	poetry run mypy src

ci:
	make lint
	make test
	make cov-report

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache __pycache__ */__pycache__ */*/__pycache__
	rm -rf htmlcov coverage.xml .coverage
