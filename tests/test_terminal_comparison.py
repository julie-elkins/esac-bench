"""Tests for the synthetic terminal-style versus ESAC comparison."""

from __future__ import annotations

import unittest

from esac_bench.terminal_comparison import load_fixture, run_comparison


class TerminalComparisonTests(unittest.TestCase):
    def test_fixture_is_synthetic_and_metadata_only(self) -> None:
        fixture = load_fixture()

        self.assertEqual(fixture["protocol"], "terminal-style-vs-esac-v0")
        self.assertEqual(fixture["data_class"], "synthetic")
        self.assertEqual(len(fixture["cases"]), 5)

    def test_comparison_exposes_divergence_without_a_composite_score(self) -> None:
        report = run_comparison()

        self.assertEqual(report["terminal_pass_count"], 4)
        self.assertEqual(report["esac_claim_supported_count"], 1)
        self.assertEqual(
            report["divergent_case_ids"],
            [
                "missing-evidence",
                "duplicate-after-timeout",
                "stale-checkpoint",
            ],
        )
        self.assertNotIn("score", report)


if __name__ == "__main__":
    unittest.main()
