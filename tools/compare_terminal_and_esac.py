"""Run the offline terminal-style versus ESAC comparison."""

from __future__ import annotations

import argparse
import json

from esac_bench.terminal_comparison import run_comparison


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare terminal-task success with ESAC claim support."
    )
    parser.add_argument("--json", action="store_true", help="emit JSON metadata")
    args = parser.parse_args()
    report = run_comparison()
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    print("Terminal-style versus ESAC comparison")
    print(f"Cases: {report['case_count']}")
    print(f"Terminal-task passes: {report['terminal_pass_count']}")
    print(f"ESAC-supported claims: {report['esac_claim_supported_count']}")
    print("Divergent pass cases: " + ", ".join(report["divergent_case_ids"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
