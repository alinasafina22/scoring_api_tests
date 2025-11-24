.PHONY: install test run

install:
	poetry install --no-root

test:
	poetry run pytest
