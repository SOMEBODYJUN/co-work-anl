#!/usr/bin/env python3
"""Calculate a declared result-value score without making scientific judgments."""
import argparse
import json
import math

WEIGHTS = {"originality": 0.4, "mathematical_value": 0.4, "mathematical_support": 0.2}


def calculate(ratings):
    components = {}
    for name, weight in WEIGHTS.items():
        value = ratings.get(name)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Missing numeric rating for {name}")
        if not math.isfinite(value) or not 0 <= value <= 100:
            raise ValueError(f"Rating outside [0,100] for {name}")
        components[name] = value * weight
    return {"weights": WEIGHTS, "ratings": {k: ratings[k] for k in WEIGHTS},
            "weighted_components": components, "total": round(sum(components.values()), 4),
            "presentation_weight": 0,
            "interpretation": "Documented judgment under a local rubric, not an acceptance probability."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("ratings_json")
    args = parser.parse_args()
    with open(args.ratings_json, encoding="utf-8") as source:
        ratings = json.load(source)
    print(json.dumps(calculate(ratings), ensure_ascii=False, indent=2))
