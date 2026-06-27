"""Contract tests — fail against the starter stubs; make them pass.

Exactly three, each pinning one load-bearing formula with a fixed, hand-checkable
example. Get these green, then build route/simulate/CLI and match the autograder.
"""
from serving import kv_cache_bytes, request_cost, p95


def test_kv_cache_bytes_fixed_example():
    # 2 * n_layers * d_model * bytes_per_elem * seq_len
    # = 2 * 2 * 4 * 2 * 8 = 256
    assert kv_cache_bytes(n_layers=2, d_model=4, bytes_per_elem=2, seq_len=8) == 256


def test_request_cost_fixed_example():
    # 1000/1e6 * 2.0 + 500/1e6 * 6.0 = 0.002 + 0.003 = 0.005
    model = {"price_in_per_mtok": 2.0, "price_out_per_mtok": 6.0}
    assert request_cost(1000, 500, model) == 0.005


def test_p95_nearest_rank_fixed_list():
    # N = 20, rank = ceil(0.95 * 20) = 19 -> sorted[18] (0-indexed) = 19
    latencies = list(range(1, 21))  # 1..20
    assert p95(latencies) == 19
