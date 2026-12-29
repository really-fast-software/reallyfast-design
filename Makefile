.PHONY: generate check test

generate:
	python3 scripts/generate.py

check:
	python3 scripts/generate.py --check

test: check
	cd blood && blood test
