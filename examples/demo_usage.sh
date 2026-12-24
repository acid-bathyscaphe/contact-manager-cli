#!/usr/bin/env bash
set -e
python main.py --input data/input.json --output data/output.json --mode process
python main.py --input data/input.json --output data/output.json --mode process --category work
python main.py --input data/input.json --output data/output.json --mode process --search ali --domain gmail.com --verbose
python main.py --input data/input.json --output data/output.json --mode analyze
python main.py --input data/input.json --output data/output.json --mode stats --domain example.com
python -m pytest -q
python -m pytest --cov=contactmanager --cov-report=term-missing
