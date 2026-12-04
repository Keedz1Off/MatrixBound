"""Execute fresh fictional observations; no LLM, HTTP request or saved target run."""
import argparse
import hashlib
from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
from burger import CATALOG, inspect_recipe, naive_top_level_check


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("results/burger.json"))
    args = parser.parse_args()
    scenarios = {
        "BURGER-CONTROL": ["bun", "patty", "lettuce"],
        "BURGER-SLICE": ["bun", "patty", "tomato"],
        "BURGER-SAUCE": ["bun", "patty", "ketchup"],
        "BURGER-UNKNOWN": ["bun", "unknown_sauce"],
    }
    report = {"generated_at_utc": datetime.now(timezone.utc).isoformat(),
              "target": "fictional ingredient resolver", "evidence_kind": "runtime",
              "source_sha256": hashlib.sha256(Path(__file__).with_name("burger.py").read_bytes()).hexdigest(),
              "rows": []}
    for row_id, recipe in scenarios.items():
        observation = inspect_recipe(recipe, CATALOG)
        report["rows"].append({"id": row_id, "recipe": recipe, **asdict(observation)})
        print(f"{row_id}: {observation.outcome}; accepted={observation.accepted}")
    report["calibration"] = {
        "recipe": scenarios["BURGER-SAUCE"],
        "naive_accepted": naive_top_level_check(scenarios["BURGER-SAUCE"]),
        "oracle_accepted": inspect_recipe(scenarios["BURGER-SAUCE"], CATALOG).accepted,
        "meaning": "Deliberately incomplete top-level check misses the fictional sauce component.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Fresh observations written to {args.output}")


if __name__ == "__main__":
    main()
