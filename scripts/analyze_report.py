#!/usr/bin/env python3
\"\"\"Summarize Rustudio --profile-report JSON using only the Python stdlib.\"\"\"
import argparse
import json
import sys
from pathlib import Path

def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--top", type=int, default=15)
    args = parser.parse_args()

    try:
        data = json.loads(args.report.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"Erro ao ler JSON: {exc}", file=sys.stderr)
        return 2

    capture = data.get("capture", {})
    print("Rustudio profile summary")
    for key in ("app", "build", "platform", "context", "duration_s", "display_frames"):
        if key in capture:
            print(f"{key}: {capture[key]}")

    frames = data.get("frames", {})
    print("\nFrame timings (mean / p95 / p99 ms)")
    for name, stats in frames.items():
        if not isinstance(stats, dict):
            continue
        print(
            f"- {name}: {number(stats.get('mean_ms')):.3f} / "
            f"{number(stats.get('p95_ms')):.3f} / "
            f"{number(stats.get('p99_ms')):.3f}"
        )

    scopes = data.get("scopes", [])
    if not isinstance(scopes, list):
        scopes = []
    scopes.sort(
        key=lambda x: number(x.get("self_ms_per_frame", x.get("self_minstr_per_frame", 0))),
        reverse=True,
    )
    print("\nTop scopes (self cost per frame)")
    for item in scopes[:max(1, args.top)]:
        cost = item.get("self_ms_per_frame")
        unit = "ms/frame"
        if cost is None:
            cost = item.get("self_minstr_per_frame", 0)
            unit = "M instructions/frame"
        print(
            f"- {item.get('name', '?')}: {number(cost):.5f} {unit}; "
            f"calls/frame={number(item.get('calls_per_frame')):.2f}; "
            f"source={item.get('source', '?')}"
        )

    print("\nObservação: custo alto não prova sozinho que um scope é o gargalo da inicialização.")
    print("Cruze os dados com a ação medida e repita os testes.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
