# RetrievalLab

A measured retrieval system for developer documentation, built to answer one question honestly: **how well do standard search methods handle messy real-user queries (Hinglish, typos, shorthand), and can fine-tuning help?**

> **Status: early build** Project scaffolding and text-cleaning utilities are in place. No retrieval results exist yet. This README will be updated with measured numbers once the evaluation is complete. Nothing here is a claim until it appears in the results table below.

## What this project is

Hinglish means Hindi written in Latin letters, often mixed with English (for example: `pandas me khali values kaise handle kare`). Research suggests code-switched queries can hurt even strong multilingual retrievers, but how much this matters for developer-documentation search with small, CPU-friendly models has not been shown. This project measures it.

The plan:

1. Build a **leakage-free evaluation set** from permissively licensed open-source documentation.
2. Benchmark **BM25**, **pretrained dense retrieval**, and **hybrid (RRF)** search on English, Hinglish, and noisy-query slices.
3. Compare systems with **paired-bootstrap confidence intervals** instead of eyeballing scores.
4. *(Stretch)* Fine-tune an embedding model, evaluate a reranker, and serve the best pipeline on a CPU.

Everything is designed to run on a CPU-only laptop. Any training uses free GPU notebooks.

## Evaluation principles

- **Split by document**, not by chunk, and keep near-duplicate clusters in one split.
- **Hand-written test queries**. LLM-drafted queries are reported separately.
- **Tune on the dev split only**. Evaluate the test split once.
- **Paired bootstrap** on per-query results to compare systems.
- Report English, Hinglish, and noisy-query slices separately.

## Roadmap

- [x] Week 1: repo structure, text-cleaning utilities, tests *(in progress)*
- [ ] Week 2: data handling, licensing checks, leakage demo
- [ ] Week 3: embeddings and semantic search
- [ ] Week 4: retrieval metrics (coded from scratch), BM25, dense, hybrid
- [ ] Week 7: feasibility gate (license check, 30 verified queries, baseline numbers)
- [ ] Week 8: corpus, near-duplicate check, frozen document-level splits, leakage test
- [ ] Week 9: evaluation set (about 200 queries) and harness with bootstrap
- [ ] Week 10: baselines and results table v1
- [ ] Week 12: fine-tuned embedder and ablations
- [ ] Week 13 to 15: reranker, ONNX INT8, FastAPI service, CI regression gate, write-up

## Results

Not yet available. This table will be filled with measured values only.

| System | Overall Recall@5 (95% CI) | English | Hinglish | Notes |
|---|---|---|---|---|
| BM25 | TBD | TBD | TBD | |
| Dense (zero-shot) | TBD | TBD | TBD | |
| Hybrid (RRF) | TBD | TBD | TBD | |

## Getting started

Requires Python 3.11+. On Windows (PowerShell):

```powershell
git clone https://github.com/ATripathi14/retrievallab.git
cd retrievallab
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install pytest ruff
```

Dependencies will be pinned in `requirements.txt` as they are added to the project. Until that file exists, install only what the current tests need, as shown above.

Run the tests and linter:

```powershell
pytest
ruff check .
```

## Repository layout

```
retrievallab/
├── src/retrievallab/
│   └── ingest/          # Text cleaning, JSONL helpers (Week 1)
├── tests/               # Unit tests
├── configs/             # Experiment settings (added as needed)
├── data/                # Raw and processed data are git-ignored
├── docs/                # Notes and write-ups
├── notebooks/           # Kaggle training notebooks (later weeks)
├── scripts/             # Helper scripts (later weeks)
└── app/                 # API and demo (later weeks)
```

Folders for later weeks are created as their work begins.

## Data and licensing

The corpus will consist of documentation from open-source libraries whose licenses permit this use. Each source, its license, the commit hash, and the snapshot date will be recorded in `data/DATA_CARD.md`, which is written in Week 8. Raw and processed documentation text is not committed to this repository.

## Known limitations and open questions

- Whether Hinglish queries are a large enough problem for developer-docs search is **unproven** until measured.
- A small evaluation set produces wide confidence intervals. Some comparisons may be inconclusive, and that will be reported as such.
- Synthetic (LLM-generated) training queries can carry the generator's style. Hand-written test queries are the main protection.
- One domain (developer documentation) and two query languages only.

## License

Code is released under the MIT License (see `LICENSE`). Documentation sources retain their own licenses; see `data/DATA_CARD.md` once it exists.
