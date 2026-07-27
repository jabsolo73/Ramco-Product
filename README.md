# OpenWeb Framework

## Stable Setup with Poetry and EXE Build

- Prerequisites: Python 3.9–3.11, Windows CMD, internet access.

### Create venv and install
- Install Poetry:
```
python -m pip install --user poetry
```
- Configure and install deps:
```
poetry config virtualenvs.in-project true
poetry install --no-root
```

### Run the apps
- Main:
```
poetry run python main.py
```
- Parallel:
```
poetry run python ParallelExecution\parallel_main.py
```
- PDF Extractor:
```
poetry run python pdf_extractor\rpa_pdf_extractor_main.py
```

### Build Windows executables
- One-shot build script:
```
scripts\build.cmd
```
- Artifacts are placed under `dist\`.

### Notes
- Dependencies are primarily tracked in `requirements.txt`. The build script installs them inside Poetry venv and exports a lock snapshot to `.venv_requirements.txt`.
- Adjust `pyproject.toml` `[tool.poetry.scripts]` if you want `poetry run openweb` style commands.
# openwebframework


## Action List

### Export File,Iframe Assert File

```
Element Reference : Button ID
Data Reference : Key,Value;Key,Value;Key,Value...,
Implemented Date : 30-04-2025
```
