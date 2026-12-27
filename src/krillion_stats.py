"""Zero-dependency statistical utilities for Krillion & Noillirk Daily Dive analysis.

Derived topic summary counts come from the community-maintained CC BY 4.0
Krillion Daily Dive Dataset (https://github.com/imdehydrated/krillion-dataset)
as structured on Krillion Index (https://krillionindex.com/).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

VALID_ROUND_TIERS = (100, 85, 60, 30, 15, 10, 0)
METERS_PER_POINT = 10
ROUNDS_PER_DIVE = 7
MAX_DIVE_SCORE = 700
MAX_DIVE_DEPTH_M = 7000

# NOAA real-ocean depth zone boundaries (meters).
# Provided as real-ocean context rather than verified in-game zone unlocks.
NOAA_OCEAN_ZONES = (
    (0, 200, "Sunlight zone (Epipelagic)"),
    (200, 1000, "Twilight zone (Mesopelagic)"),
    (1000, 4000, "Midnight zone (Bathypelagic)"),
    (4000, 6000, "Abyssal zone (Abyssopelagic)"),
    (6000, 11000, "Hadal zone (Hadalpelagic)"),
)


def load_topic_summary(path: str | Path | None = None) -> dict[str, Any]:
    """Load the structured 15-topic summary JSON."""
    target = Path(path) if path else Path(__file__).resolve().parent.parent / "data" / "topic_summary.json"
    with target.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def score_to_depth_meters(points: int) -> int:
    """Convert Krillion points to diving depth (100 pts = 1,000 m)."""
    if not isinstance(points, int) or points < 0 or points > MAX_DIVE_SCORE:
        raise ValueError(f"Points must be an integer between 0 and {MAX_DIVE_SCORE}, got {points!r}")
    return points * METERS_PER_POINT


def classify_noaa_ocean_zone(depth_meters: int) -> str:
    """Map a diving depth in meters to its corresponding NOAA real-ocean zone."""
    if depth_meters < 0:
        raise ValueError("Depth must be non-negative")
    for low, high, label in NOAA_OCEAN_ZONES:
        if low <= depth_meters < high:
            return label
    return NOAA_OCEAN_ZONES[-1][2]


def evaluate_dive(round_scores: list[int]) -> dict[str, Any]:
    """Evaluate a 7-round Krillion dive and compute total points, depth, and zone."""
    if len(round_scores) != ROUNDS_PER_DIVE:
        raise ValueError(f"A standard Krillion dive has exactly {ROUNDS_PER_DIVE} rounds")
    for idx, score in enumerate(round_scores, 1):
        if score not in VALID_ROUND_TIERS:
            raise ValueError(f"Round {idx} score {score!r} is not in valid tiers {VALID_ROUND_TIERS}")
    total_points = sum(round_scores)
    depth_m = score_to_depth_meters(total_points)
    return {
        "round_scores": list(round_scores),
        "total_points": total_points,
        "max_points": MAX_DIVE_SCORE,
        "depth_meters": depth_m,
        "noaa_ocean_zone": classify_noaa_ocean_zone(depth_m),
        "deep_cut_rounds_85_plus": sum(1 for s in round_scores if s >= 85),
        "perfect_100_rounds": sum(1 for s in round_scores if s == 100),
    }


def round_tier_depth_delta(lower_tier: int, higher_tier: int) -> int:
    """Return depth gained (meters) by upgrading a single round between two valid tiers."""
    if lower_tier not in VALID_ROUND_TIERS or higher_tier not in VALID_ROUND_TIERS:
        raise ValueError("Both tiers must be valid Krillion scoring tiers")
    return (higher_tier - lower_tier) * METERS_PER_POINT


def top_k_topic_share(summary: dict[str, Any], k: int = 4) -> dict[str, Any]:
    """Calculate prompt concentration across the top-k most frequent topics."""
    topics = sorted(summary["topics"], key=lambda t: t["recorded_prompts"], reverse=True)
    total_prompts = sum(t["recorded_prompts"] for t in topics)
    selected = topics[:k]
    selected_prompts = sum(t["recorded_prompts"] for t in selected)
    return {
        "top_k": k,
        "topic_names": [t["name"] for t in selected],
        "selected_prompts": selected_prompts,
        "total_prompts": total_prompts,
        "share_percent": round(selected_prompts / total_prompts * 100, 2) if total_prompts else 0.0,
    }


def main() -> None:
    summary = load_topic_summary()
    snap = summary["dataset_snapshot"]
    top4 = top_k_topic_share(summary, 4)
    print(f"Krillion Daily Dive Archive Summary ({snap['archived_dives']} dives, {snap['recorded_prompts']} prompts)")
    print(f"Known upstream permanent gaps: {snap['known_upstream_gaps']}")
    print(f"Top 4 topics ({', '.join(top4['topic_names'])}): {top4['selected_prompts']}/{top4['total_prompts']} ({top4['share_percent']}%)")
    sample = evaluate_dive([100, 85, 85, 60, 60, 30, 0])
    print(f"Sample dive {sample['round_scores']} -> {sample['total_points']} pts / {sample['depth_meters']} m ({sample['noaa_ocean_zone']})")


if __name__ == "__main__":
    main()
