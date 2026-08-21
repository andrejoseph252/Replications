.PHONY: all data analysis figures clean check
PY := uv run python

all: data analysis figures

data: data/processed/analysis.parquet

data/raw/.downloaded:
	$(PY) src/01_download.py
	@touch $@

data/processed/analysis.parquet: data/raw/.downloaded src/02_clean.py config/config.yaml
	$(PY) src/02_clean.py

analysis: data
	$(PY) src/03_analyze.py

figures: data
	$(PY) src/04_figures.py

# Remove everything the pipeline generates, but never raw data.
clean:
	rm -rf data/interim/* data/processed/* output/logs/*
	find data output -type d -empty -exec touch {}/.gitkeep \;

check:
	shasum -a 256 -c data/raw/CHECKSUMS.txt
