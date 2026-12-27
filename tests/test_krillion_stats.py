import csv
import unittest
from pathlib import Path

from src.krillion_stats import (
    classify_noaa_ocean_zone,
    evaluate_dive,
    load_topic_summary,
    round_tier_depth_delta,
    score_to_depth_meters,
    top_k_topic_share,
)


class KrillionStatsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.summary = load_topic_summary()

    def test_topic_counts_match_snapshot(self) -> None:
        topics = self.summary["topics"]
        snap = self.summary["dataset_snapshot"]
        self.assertEqual(len(topics), 15)
        self.assertEqual(sum(t["recorded_prompts"] for t in topics), snap["recorded_prompts"])
        self.assertEqual(snap["recorded_prompts"], 1119)
        self.assertEqual(sum(t["recorded_100pt_samples"] for t in topics), snap["recorded_100pt_samples"])
        self.assertEqual(snap["recorded_100pt_samples"], 369)
        self.assertEqual(snap["known_upstream_gaps"], [148, 152])

    def test_csv_matches_json_totals(self) -> None:
        csv_path = Path(__file__).resolve().parent.parent / "data" / "topic_summary.csv"
        with csv_path.open("r", encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 15)
        self.assertEqual(sum(int(r["recorded_prompts"]) for r in rows), 1119)
        self.assertEqual(sum(int(r["recorded_100pt_samples"]) for r in rows), 369)

    def test_top4_concentration(self) -> None:
        top4 = top_k_topic_share(self.summary, 4)
        self.assertEqual(top4["selected_prompts"], 531)
        self.assertAlmostEqual(top4["share_percent"], 47.45, places=2)

    def test_score_depth_and_zones(self) -> None:
        self.assertEqual(score_to_depth_meters(100), 1000)
        self.assertEqual(score_to_depth_meters(700), 7000)
        self.assertEqual(round_tier_depth_delta(30, 85), 550)
        self.assertEqual(classify_noaa_ocean_zone(150), "Sunlight zone (Epipelagic)")
        self.assertEqual(classify_noaa_ocean_zone(4200), "Abyssal zone (Abyssopelagic)")
        self.assertEqual(classify_noaa_ocean_zone(6500), "Hadal zone (Hadalpelagic)")

    def test_evaluate_dive_and_validation(self) -> None:
        res = evaluate_dive([100, 85, 60, 60, 60, 30, 25 - 10])
        self.assertEqual(res["total_points"], 410)
        self.assertEqual(res["depth_meters"], 4100)
        self.assertEqual(res["deep_cut_rounds_85_plus"], 2)
        self.assertEqual(res["perfect_100_rounds"], 1)
        with self.assertRaises(ValueError):
            evaluate_dive([100, 85, 60])
        with self.assertRaises(ValueError):
            evaluate_dive([100, 99, 60, 30, 15, 10, 0])


if __name__ == "__main__":
    unittest.main()
