"""
Inference economics + serving logic. Everything here is pure arithmetic over the
provided workload + fleet — no model is ever called. The three contract tests in
tests/ pin the load-bearing formulas (cost, KV-cache bytes, p95). Make them pass,
then build the router, the cache simulation, and the CLI on top.

Vectorise or loop as you like — the dataset is small (600 requests). Keep the
cost/KV/p95 math exact: there is one correct answer and the autograder checks it.
"""
from __future__ import annotations
import csv
import json
from typing import Any


# --- Loaders (implement these; they are not pinned by a test) ---------------

def load_workload(path: str) -> list[dict]:
    """Load workload.csv into a list of request dicts.

    Each request should have int `input_tokens`, `output_tokens`,
    `required_quality`, plus `request_id` and `prompt_hash` strings.
    """
    raise NotImplementedError("Implement load_workload")


def load_fleet(path: str) -> list[dict]:
    """Load fleet.json into a list of model dicts (as stored)."""
    raise NotImplementedError("Implement load_fleet")


# --- Core formulas (pinned by the contract tests) ---------------------------

def request_cost(in_tok: int, out_tok: int, model: dict) -> float:
    """USD cost of serving one request on `model`.

    cost = in_tok / 1e6 * model['price_in_per_mtok']
         + out_tok / 1e6 * model['price_out_per_mtok']
    """
    raise NotImplementedError("Implement request_cost")


def kv_cache_bytes(n_layers: int, d_model: int, bytes_per_elem: int,
                   seq_len: int) -> int:
    """Bytes held in the KV cache for one sequence of length `seq_len`.

    Both the key tensor and the value tensor are stored, hence the leading 2:
        2 * n_layers * d_model * bytes_per_elem * seq_len
    """
    raise NotImplementedError("Implement kv_cache_bytes")


def p95(latencies: list[float]) -> float:
    """The 95th-percentile latency by the NEAREST-RANK method.

    Sort ascending, take rank = ceil(0.95 * N) (1-indexed), return that element.
    For N = 20 the rank is 19, i.e. sorted[18] (0-indexed).
    """
    raise NotImplementedError("Implement p95")


# --- Routing + simulation (implement these on top of the formulas) ----------

def route(request: dict, fleet: list[dict]) -> dict:
    """Pick the CHEAPEST model in `fleet` whose quality_tier meets the request's
    required_quality, for THIS request's token split.

    Consider only models with quality_tier >= request['required_quality'];
    among those, return the one with the lowest request_cost for this request.
    """
    raise NotImplementedError("Implement route")


def simulate(workload: list[dict], fleet: list[dict],
             use_cache: bool) -> dict:
    """Run the router over the whole workload and total the cost.

    For each request, route it and add its cost. If `use_cache` is True, the
    FIRST request with a given prompt_hash is paid for and cached; every later
    request with the same prompt_hash is served for free.

    Return at least {"total_cost": float, "served": int, "cache_hits": int}.
    """
    raise NotImplementedError("Implement simulate")
