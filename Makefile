# Local shortcuts for checking the indicator and its Python tools: run `make help`.
#
# make only wraps the script of tools/ and repeats the checks of .github/workflows/, so that
# a change is verified the same way locally and in CI. Pine Script itself is compiled by
# TradingView only: docs/TESTING.md lists the checks to run on a chart.

# uv runs the tools in the environment of pyproject.toml, with the versions of uv.lock
# (created in .venv on the first run).
UV ?= uv

.DEFAULT_GOAL := all
.PHONY: all check test cover hooks clean help

# Shell functions shared by the recipes. Every recipe below is one shell script
# that starts with $(SH); no comment may appear inside this block.
#   need TOOL HINT   stop with a clear message when TOOL is missing
define SH
set -eu; \
need() { \
  command -v "$$1" >/dev/null 2>&1 || { echo "error: '$$1' not found: $$2" >&2; exit 1; }; \
}; \
uv="install uv (brew install uv, or see https://docs.astral.sh/uv/)"
endef

# Everything CI checks, except the hooks: the indicator first, then the tools.
all: check test

# The static checks of the indicator source and of the documentation (tools/check.py).
check:
	@$(SH); need "$(UV)" "$$uv"; \
	$(UV) run --quiet tools/check.py

# The Python tools themselves: lint, formatting, types and unit tests (settings in
# pyproject.toml). Nothing is modified: a problem is reported, as in CI.
test:
	@$(SH); need "$(UV)" "$$uv"; \
	$(UV) run --quiet ruff check tools tests; \
	$(UV) run --quiet ruff format --check tools tests; \
	$(UV) run --quiet ty check; \
	$(UV) run --quiet pytest -q

# The unit tests again, with the lines and branches of tools/ that no test runs.
cover:
	@$(SH); need "$(UV)" "$$uv"; \
	$(UV) run --quiet pytest -q --cov

# Git hooks of .pre-commit-config.yaml, run by git before each commit: installed once per
# clone, then run on every file of the repository.
hooks:
	@$(SH); need "$(UV)" "$$uv"; \
	$(UV) run --quiet pre-commit install; \
	$(UV) run --quiet pre-commit run --all-files

# Caches and reports of the tools; .venv stays (delete it by hand, uv creates it again).
clean:
	rm -rf .pytest_cache .ruff_cache .coverage htmlcov
	find tools tests -type d -name __pycache__ -prune -exec rm -rf {} +

help:
	@echo "make            every check below except the hooks (same as: make check test)"
	@echo "make check      static checks of the indicator source and of the documentation"
	@echo "make test       lint, type-check and test the Python tools of tools/"
	@echo "make cover      the unit tests, with the lines of tools/ that no test runs"
	@echo "make hooks      install the git hooks (pre-commit) and run them on every file"
	@echo "make clean      delete the caches and reports of the tools"
	@echo
	@echo "Options:  UV=/path/to/uv   another uv than the one of PATH"
