"""Task 1 data loading tests."""

from __future__ import annotations

from pathlib import Path
import subprocess
import unittest

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class TestTask1Loading(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        subprocess.run(
            ["python", "src/task1_pipeline.py"],
            cwd=PROJECT_ROOT,
            check=True,
            capture_output=True,
            text=True,
        )

    def test_raw_files_load(self) -> None:
        unified = pd.read_csv(
            PROJECT_ROOT / "data" / "raw" / "ethiopia_fi_unified_data.csv",
            sep=None,
            engine="python",
        )
        reference = pd.read_csv(PROJECT_ROOT / "data" / "raw" / "reference_codes.csv")

        self.assertGreater(len(unified), 0)
        self.assertGreater(len(reference), 0)

    def test_processed_files_load(self) -> None:
        enriched = pd.read_csv(PROJECT_ROOT / "data" / "processed" / "ethiopia_fi_unified_data_enriched.csv")
        core = pd.read_csv(PROJECT_ROOT / "data" / "processed" / "observations_events_targets.csv")
        impact = pd.read_csv(PROJECT_ROOT / "data" / "processed" / "impact_links.csv")

        self.assertGreater(len(enriched), 0)
        self.assertGreater(len(core), 0)
        self.assertGreater(len(impact), 0)


if __name__ == "__main__":
    unittest.main()
