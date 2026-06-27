"""CLI:  python -m serving.cli dataset/workload.csv dataset/fleet.json

Writes a machine-readable summary to outputs/summary.json with the naive cost,
the router cost, the router+cache cost, the cost reduction, and your KV-cache and
p95 reference numbers. That JSON is what you submit to the autograder.
"""
import argparse
import json
import os

from .router import (
    load_workload,
    load_fleet,
    kv_cache_bytes,
    p95,
    simulate,
)


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Inference cost + serving router over a workload and fleet.")
    ap.add_argument("workload", help="Path to workload.csv")
    ap.add_argument("fleet", help="Path to fleet.json")
    ap.add_argument("--out", default="outputs/summary.json",
                    help="Where to write the summary JSON")
    args = ap.parse_args()

    workload = load_workload(args.workload)
    fleet = load_fleet(args.fleet)

    naive_model = max(fleet, key=lambda m: m["quality_tier"])

    # TODO: compute these with your functions.
    #   naive_cost   = every request on `naive_model`, no cache
    #   router_cost  = simulate(workload, fleet, use_cache=False)["total_cost"]
    #   optimal_cost = simulate(workload, fleet, use_cache=True)["total_cost"]
    #   reduction    = (naive_cost - optimal_cost) / naive_cost
    #   kv_bytes_ref = kv_cache_bytes(...) for opus-s1 at seq_len = 2048
    #   p95_ref      = p95([...the fixed latency list from the brief...])
    summary = {
        "naive_cost": None,
        "router_cost": None,
        "optimal_cost": None,
        "reduction": None,
        "kv_bytes_ref": None,
        "p95_ref": None,
    }

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"Wrote {args.out}")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
