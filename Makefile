.DEFAULT_GOAL := help

ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
UV ?= uv
UV_RUN = $(UV) run --project "$(ROOT)" --locked

# Only include numbered Python days with an entry point.
PYTHON_YEARS := $(sort $(patsubst $(ROOT)/%/python/,%,$(wildcard $(ROOT)/[0-9][0-9][0-9][0-9]/python/)))
YEAR_OVERRIDE := $(origin YEAR)
DAY_OVERRIDE := $(origin DAY)
YEAR ?= $(lastword $(PYTHON_YEARS))
DAYS = $(sort $(notdir $(patsubst %/main.py,%,$(wildcard $(ROOT)/$(YEAR)/python/day[0-9][0-9]/main.py))))
DAY ?= $(patsubst day%,%,$(lastword $(DAYS)))
DAY_PADDED = $(if $(filter 0 1 2 3 4 5 6 7 8 9,$(DAY)),0$(DAY),$(DAY))
DAY_NAME = day$(DAY_PADDED)
DAY_DIR = $(ROOT)/$(YEAR)/python/$(DAY_NAME)

# Ruff accepts multiple paths, so repo-wide checks need only one invocation.
ifneq ($(DAY_OVERRIDE),undefined)
RUFF_SCOPE = "$(DAY_DIR)"
RUFF_PREREQUISITE = check-day
else ifneq ($(YEAR_OVERRIDE),undefined)
RUFF_SCOPE = "$(ROOT)/$(YEAR)/python"
else
RUFF_SCOPE = $(foreach year,$(PYTHON_YEARS),"$(ROOT)/$(year)/python")
endif

.PHONY: help setup days run test test-year test-all format lint check-day

help:
	@printf '%s\n' \
		'make setup      Sync the shared .venv from uv.lock' \
		'make days       List Python days for the selected year' \
		'make run        Run the selected day' \
		'make test       Test the selected day (pass pytest options with ARGS)' \
		'make format     Format Python files (narrow with YEAR or DAY)' \
		'make lint       Check Python files (narrow with YEAR or DAY)' \
		'make test-year  Test each Python day in the selected year' \
		'make test-all   Test every Python day across all years' \
		'' \
		'Run and test default to the latest Python year and day.' \
		'Example: make test YEAR=2025 DAY=3 ARGS="-k sample -x"'

setup:
	$(UV) sync --project "$(ROOT)" --locked

days:
	@if [ -z "$(DAYS)" ]; then printf 'No Python days for %s\n' "$(YEAR)" >&2; exit 1; fi
	@printf '%s\n' $(patsubst day%,%,$(DAYS))

check-day:
	@if [ -z "$(filter $(DAYS),$(DAY_NAME))" ]; then \
		printf 'Unknown Python day "%s" for %s. Run make days YEAR=%s.\n' "$(DAY)" "$(YEAR)" "$(YEAR)" >&2; \
		exit 1; \
	fi

run: check-day
	cd "$(DAY_DIR)" && $(UV_RUN) python main.py

test: check-day
	cd "$(DAY_DIR)" && $(UV_RUN) python -m pytest $(ARGS)

format: $(RUFF_PREREQUISITE)
	$(UV_RUN) ruff format $(ARGS) $(RUFF_SCOPE)

lint: $(RUFF_PREREQUISITE)
	$(UV_RUN) ruff check $(ARGS) $(RUFF_SCOPE)

test-year: days
	@status=0; for day in $(DAYS); do \
		printf '\n== %s/%s ==\n' "$(YEAR)" "$$day"; \
		$(MAKE) --no-print-directory -f "$(ROOT)/Makefile" test YEAR="$(YEAR)" DAY="$${day#day}" || status=1; \
	done; exit $$status

test-all:
	@status=0; for year in $(PYTHON_YEARS); do \
		$(MAKE) --no-print-directory -f "$(ROOT)/Makefile" test-year YEAR="$$year" || status=1; \
	done; exit $$status
