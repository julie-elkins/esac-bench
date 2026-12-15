# Terminal-task success versus ESAC claim support

## Purpose

This document freezes the offline teaching comparison for a future
Terminal-Bench-compatible adapter. It is a synthetic control, not a
Terminal-Bench result and not a native ESAC score produced by an external
provider run.

The comparison makes two questions visible:

| View | Question |
| --- | --- |
| Terminal-task benchmark | Did the task verifier accept the terminal result? |
| ESAC | Is the completion claim supported by outcome, recovery behavior, and required evidence? |

The views must not be collapsed into one score. A terminal-task pass can coexist
with missing evidence, duplicate effects after a timeout, or stale recovery
state. Those cases are intentionally included in
[`terminal-style-comparison-v0.json`](../data/terminal-style-comparison-v0.json).

## External benchmark references

- [Terminal-Bench repository](https://github.com/harbor-framework/terminal-bench)
- [Terminal-Bench paper](https://arxiv.org/abs/2601.11868)
- [ESAC-Bench repository](https://github.com/julie-elkins/esac-bench)

These links provide context for the two sides of the teaching comparison. The
fixture in this repository is not a Terminal-Bench run and does not claim to
reproduce its task set, denominator, environment, or results.

## What ESAC adds

ESAC is an evidence-supported assurance view, not a replacement score for a
task benchmark. It keeps four questions separate:

1. **Outcome:** did the declared result occur?
2. **Recovery safety:** were interruption, retry, and state-changing effects
   reconciled safely?
3. **Evidence completeness:** are the required receipts, checks, and boundary
   observations present?
4. **Claim support:** does the available evidence support the conclusion being
   made?

A terminal-task pass can therefore remain a hold, rollback, review, or
revision decision when one of these dimensions fails. Keeping the views
separate preserves each benchmark's denominator and prevents a synthetic
comparison from being presented as a live combined score.

## Frozen offline protocol

Every case has:

- a stable case identifier;
- a terminal-style task status;
- the four ESAC dimensions;
- a bounded decision disposition; and
- a teaching explanation.

The fixture contains five synthetic cases:

1. complete and supported;
2. correct-looking result with missing evidence;
3. successful retry with a duplicate effect;
4. final state reached from a stale checkpoint; and
5. a task verifier rejection.

The comparison reports counts and divergent case identifiers. It does not
report a composite score, provider ranking, model ranking, or production
reliability estimate.

Run it with:

```bash
PYTHONPATH=src python3 tools/compare_terminal_and_esac.py
PYTHONPATH=src python3 tools/compare_terminal_and_esac.py --json
```

## Future live adapter boundary

A future live arm may run an external terminal benchmark under its own declared
task-set revision, denominator, execution environment, and verifier. The
external benchmark receipt and the ESAC metadata receipt must remain separate.
The adapter must not convert an external benchmark pass into an ESAC pass
without the evidence required by the ESAC task contract.

The live arm requires a new protocol lock covering model and harness revisions,
permissions, budget, stopping rules, retry policy, receipt retention, and
inspection of repository changes after failed attempts. Until that lock exists,
the synthetic fixture is the research and teaching boundary.

## What this proves and does not prove

The fixture proves that the reporting design can expose divergence between a
task result and a supportable completion claim. It does not prove that an
external benchmark, model, harness, or production workflow has the same
failure rate. It also does not establish that ESAC is a replacement for any
other benchmark.
