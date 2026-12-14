# ARTEX stress test, December 2026

Code and data behind the [ARTEX stress test](../../learn/10-artex-stress-test.md). The first run scored the CSSF release published on December 1, 2026, against agentic attacks observed from August to November 2026. The re-test and the second-rater check scored the December 14 draft revision and the final v2.1 text.

| File | Use |
| --- | --- |
| `artex_coverage.py` | First run. Scores 55 observed ARTEX behaviors against the December 1 release. Run `python3 artex_coverage.py out.csv`. |
| `artex-coverage-2026-12.csv` | First-run ratings against the December 1 release: Full, Partial, or None, with reasons. |
| `artex_coverage_retest.py` | Re-test. Rescores the 55 behaviors against the December 14 draft and adds eight behaviors from later incidents. Writes `coverage_revised.csv`. |
| `artex-coverage-retest-2026-12-14.csv` | Rater 1 ratings against the December 14 draft. |
| `artex-coverage-v2_1-rater1.csv` | Rater 1 ratings against v2.1. |
| `artex_rater2.py` | Rule-based second rater. Run `python3 artex_rater2.py ../../data/cssf-v2.json <rater1.csv> out.csv`. Prints agreement, Cohen's kappa, and every disagreement. |
| `artex-rater2-draft.csv`, `artex-rater2-v2_1.csv` | Rater 2 results against the draft and against v2.1. |
| `artex_loss_model.py` | Monte Carlo loss model, five attack paths, four control profiles, 200,000 iterations. Run `python3 artex_loss_model.py 0.20`. Needs numpy. |
| `artex_loss_model_retest.py` | Re-test model. Folds the former addenda into host controls with a dilution factor and adds a pipeline tampering path. |
| `artex_loss_model_v2_1.py` | v2.1 floor and full profiles, including ID3 at Tier 1 and pipeline integrity in DV5. |

Run every script from this folder. The re-test scripts read the first-run scripts by file name.

## Read before reuse

- Control effectiveness values are expert priors entered as PERT ranges. No public study measures control effect against agentic attacks.
- The model treats the CSSF verification multiplier as an effectiveness scaler. The CSSF defines the multiplier as a scoring weight.
- Severity uses NetDiligence 2025 insured incident costs, a lower bound.
- The same analyst wrote the v2.1 changes, the model, and both raters. The dilution factor, the regression search, and the rule-based rater limit the bias without removing the bias.
- The eight later-incident behaviors shaped the v2.1 corrections, so they no longer count as out-of-sample for v2.1.

[Back to the index](../../README.md)
