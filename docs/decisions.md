# Decision log

## Package layout
- Options: package at the repo root, or under `src/` with an editable install.
- Chosen: `src/` with `pip install -e .`.
- Evidence: without the install, scripts fail with `ModuleNotFoundError`.