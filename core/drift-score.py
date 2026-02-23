"""
Drift Score Calculator
Compares a snapshot against the brand baseline and outputs a drift score.
"""

import json
import sys
from pathlib import Path

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


def load(path):
    content = Path(path).read_text()
    if path.endswith(('.yaml', '.yml')):
        if not HAS_YAML:
            raise ImportError("pip install pyyaml")
        return yaml.safe_load(content)
    return json.loads(content)


def color_drift(baseline_colors, actual_colors):
    """Calculate color drift as percentage of off-palette colors."""
    if not actual_colors:
        return 0
    baseline_set = set(c.lower() for c in baseline_colors)
    off_brand = [c for c in actual_colors if c.lower() not in baseline_set]
    return (len(off_brand) / len(actual_colors)) * 100


def tone_drift(baseline_tone, actual_tone):
    """Calculate tone drift as average deviation across dimensions."""
    drifts = []
    for key in baseline_tone:
        if key in actual_tone and isinstance(baseline_tone[key], (int, float)):
            drifts.append(abs(baseline_tone[key] - actual_tone[key]) * 100)
    return sum(drifts) / max(len(drifts), 1)


def calculate_drift(baseline, snapshot):
    """Calculate overall drift score."""
    scores = {}

    # Color drift
    measurements = snapshot.get("measurements", {})
    baseline_colors = baseline.get("visual", {}).get("primary_colors", []) + baseline.get("visual", {}).get("secondary_colors", [])
    actual_colors = measurements.get("colors_used", [])
    scores["color"] = color_drift(baseline_colors, actual_colors)

    # Tone drift
    baseline_tone = baseline.get("tone", {})
    actual_tone = measurements.get("tone_score", {})
    scores["tone"] = tone_drift(baseline_tone, actual_tone)

    # Font drift
    expected_font = baseline.get("visual", {}).get("primary_font", "")
    actual_font = measurements.get("font_primary", "")
    scores["typography"] = 0 if expected_font.lower() == actual_font.lower() else 50

    # Overall
    weights = {"color": 0.3, "tone": 0.35, "typography": 0.2}
    remaining = 1 - sum(weights.values())
    overall = sum(scores.get(k, 0) * weights.get(k, remaining) for k in scores)

    return {"dimensions": scores, "overall": round(overall, 1)}


def alert_level(score):
    if score <= 15: return "GREEN - Normal variance"
    if score <= 35: return "YELLOW - Notable drift"
    if score <= 60: return "ORANGE - Significant drift"
    return "RED - Critical drift"


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python drift-score.py --baseline <baseline.yaml> --snapshot <snapshot.json>")
        sys.exit(1)

    args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    baseline = load(args.get("--baseline", ""))
    snapshot = load(args.get("--snapshot", ""))

    result = calculate_drift(baseline, snapshot)

    print(f"\nDrift Report")
    print("-" * 40)
    for dim, score in result["dimensions"].items():
        print(f"  {dim}: {score:.1f}")
    print("-" * 40)
    print(f"  Overall: {result['overall']}")
    print(f"  Alert: {alert_level(result['overall'])}")
