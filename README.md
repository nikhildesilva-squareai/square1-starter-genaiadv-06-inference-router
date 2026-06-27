# Square 1 AI — Starter: Inference Cost & Serving Router

> Starter kit for a **Square 1 AI · Advanced Generative AI** project. Function stubs + contract tests (they FAIL until you implement them) + the provided dataset. The dataset is 100% synthetic and Square 1-owned. MIT licensed.

---

# Inference Cost & Serving Router — starter

Starter for Square 1 AI **Advanced Generative AI · Project 6**. Model the
inference bill of an LLM feature and route it cheaper — fully deterministically,
no model calls.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Get the data
Download `workload.csv` and `fleet.json` from your project page (Resources →
Dataset) into `dataset/`.

## Your task
Three tests define the contract — they fail until you implement the stubs in
`serving/router.py`:
```bash
pytest -q
python -m serving.cli dataset/workload.csv dataset/fleet.json
```
Build it in this order:

1. `request_cost`, `kv_cache_bytes`, `p95` — the three pinned formulas (make the
   tests pass).
2. `load_workload`, `load_fleet` — read the two files.
3. `route` — cheapest model whose `quality_tier` meets each request's
   `required_quality`.
4. `simulate(..., use_cache=False/True)` — total cost with and without a
   dedup-by-`prompt_hash` cache.
5. `cli.py` — write `outputs/summary.json` with `naive_cost`, `router_cost`,
   `optimal_cost`, `reduction`, `kv_bytes_ref`, `p95_ref`.

The naive policy routes **every** request to the strongest model. A correct
router + dedup cache cuts the bill by a wide margin — measure exactly how much.
Full brief, rubric, and references are on your Square 1 project page. MIT licensed.
