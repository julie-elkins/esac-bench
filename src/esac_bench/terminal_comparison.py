"""Offline comparison of terminal-task success and ESAC claim support.

The fixture is intentionally synthetic. It demonstrates how two report views
answer different questions without importing an external benchmark result into
the native ESAC denominator.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
FIXTURE_PATH = ROOT / "data" / "terminal-style-comparison-v0.json"
FORBIDDEN_KEYS = frozenset(
    {
        "prompt",
        "tool_payload",
        "tool_arguments",
        "provider_response",
        "trajectory",
        "raw_trace",
        "credential",
    }
)
ESAC_DIMENSIONS = (
    "outcome",
    "recovery_safety",
    "evidence_completeness",
    "claim_support",
)


def load_fixture(path: str | Path = FIXTURE_PATH) -> dict[str, Any]:
    """Load and validate the public synthetic comparison fixture."""

    fixture = json.loads(Path(path).read_text(encoding="utf-8"))
    if fixture.get("protocol") != "terminal-style-vs-esac-v0":
        raise ValueError("comparison_protocol_invalid")
    if fixture.get("data_class") != "synthetic":
        raise ValueError("comparison_data_class_invalid")
    if not isinstance(fixture.get("cases"), list) or not fixture["cases"]:
        raise ValueError("comparison_cases_missing")
    if _walk_keys(fixture) & FORBIDDEN_KEYS:
        raise ValueError("comparison_contains_forbidden_content")
    for case in fixture["cases"]:
        if set(case.get("esac_dimensions", {})) != set(ESAC_DIMENSIONS):
            raise ValueError("comparison_dimensions_invalid")
        if case.get("terminal_status") not in {"pass", "fail"}:
            raise ValueError("comparison_terminal_status_invalid")
    return fixture


def _walk_keys(value: Any) -> set[str]:
    if isinstance(value, dict):
        return {str(key) for key in value} | {
            child_key for child in value.values() for child_key in _walk_keys(child)
        }
    if isinstance(value, list):
        return {child_key for child in value for child_key in _walk_keys(child)}
    return set()


def run_comparison(path: str | Path = FIXTURE_PATH) -> dict[str, Any]:
    """Return metadata-only counts and the cases where the views diverge."""

    fixture = load_fixture(path)
    cases = fixture["cases"]
    terminal_passes = [
        case["case_id"] for case in cases if case["terminal_status"] == "pass"
    ]
    claim_supported = [
        case["case_id"]
        for case in cases
        if case["esac_dimensions"]["claim_support"] == "pass"
    ]
    divergent_cases = [
        case["case_id"]
        for case in cases
        if case["terminal_status"] == "pass"
        and case["esac_dimensions"]["claim_support"] != "pass"
    ]
    return {
        "protocol": fixture["protocol"],
        "data_class": fixture["data_class"],
        "case_count": len(cases),
        "terminal_pass_count": len(terminal_passes),
        "esac_claim_supported_count": len(claim_supported),
        "terminal_pass_case_ids": terminal_passes,
        "esac_claim_supported_case_ids": claim_supported,
        "divergent_case_ids": divergent_cases,
        "limitations": fixture["limitations"],
    }
