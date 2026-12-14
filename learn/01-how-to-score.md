---
title: "How to score the CSSF"
slug: how-to-score
category: learn
tags:
  - cssf
  - scoring
last_reviewed: 2026-12-14
---

# How to score the CSSF

![How a control scores](../assets/scoring-model.png)

## Step 1. Implemented

Answer Yes or No. A No scores zero regardless of every other field.

## Step 2. Coverage

Enter the percent of in-scope assets, identities, processes, or vendors where the control operates. Enter coverage across critical assets separately, using the systems and vendors named on the critical processes worksheet. Count what the evidence shows, not what policy requires. Coverage is a fraction of in-scope assets from the GV3 inventory, not an impression.

If you have not measured coverage, enter 0. An unmeasured control is not a working control.

## Step 3. Verification tier

Pick how you know. The evidence column on each control page tells you what to ask for.

| Tier | Multiplier | Meaning |
| --- | --- | --- |
| Asserted | 0.40 | An executive states the control exists. No document reviewed. |
| Documented | 0.55 | A written policy, standard, or design document exists. |
| Evidenced | 0.70 | A report, export, or console screenshot shows the control operating. |
| Tested | 0.85 | The control was exercised against a real or simulated failure in the last 12 months. |
| Independently validated | 1.00 | An outside assessor, auditor, or red team confirmed operation in the last 12 months. |

## Step 4. Maturity

Optional and reported only. Maturity describes process quality, not control efficacy, so maturity does not multiply into the score. A well-run process protecting 40 percent of your servers still leaves 60 percent open.

| Level | Name | Description |
| --- | --- | --- |
| 1 | Initial | Ad hoc and undocumented |
| 2 | Repeatable | Basic but inconsistent |
| 3 | Defined | Documented and standardized |
| 4 | Managed | Measured and monitored |
| 5 | Optimizing | Reviewed and improved |

## Control score

Control score equals risk weight times coverage times verification multiplier. Max possible equals the risk weight. Delta, the gap between the two, is your headroom.

## Worked example, DV1

| Field | Entry | Why |
| --- | --- | --- |
| Implemented | Yes | The tool is deployed and licensed. |
| Coverage, enterprise | 80% | 1,600 agents report healthy against 2,000 devices in the GV3 inventory. |
| Coverage, critical assets | 95% | 19 of the 20 servers supporting the top ten processes are covered. One legacy host is not. |
| Verification tier | Evidenced | A console export was reviewed. The tool was not tested against a simulated intrusion. |
| Maturity | 4 | Reported for context. Contributes nothing to the score. |
| Control score | 9 x 0.80 x 0.70 = 5.04 of 9 | 56 percent of the available points, a fair reflection of an 80 percent deployment nobody has tested. |

## Controls with several parts

NW5, ID1, ID3, NW4, DV5, and UP1 each name several required parts. Enter the coverage and verification tier of the weakest part. A control is only as strong as its least-implemented part, the same weakest-link logic the loss scenarios use.

## Floor rules

Twelve Tier 1 controls carry weight 9 or 10. If any of them is marked No, sits below 50 percent coverage, or rests on assertion alone, reported readiness caps at 60 percent. Additive scoring otherwise implies controls substitute for each other. They do not. A company with no recoverable backups and full marks elsewhere would report 95 percent readiness without the cap.

| Tier | Weight | Meaning |
| --- | --- | --- |
| Tier 1 | 9 to 10 | Load bearing. A gap caps reported readiness at 60 percent. |
| Tier 2 | 7 to 8 | High contribution to loss frequency or loss duration. |
| Tier 3 | 4 to 6 | Foundational, regulatory, or emerging. Real but lower measured contribution. |

## Readiness

Enterprise readiness equals total achieved points divided by total possible. Critical asset readiness repeats the calculation with critical-asset coverage. Where the second trails the first, the enterprise number misleads, and a gap above 5 points needs an explanation. Reported enterprise readiness is the number to quote, and the cap applies to the reported number.

## Reading order

Read the weakest loss scenario first, then the critical asset gap, then reported readiness. A composite above 80 percent with a scenario score below 40 percent means you have one open path and a comfortable average.

Area weights are not equal and are not meant to be. Do not read a low area total as a low priority.

## Base score in the self-assessment tool

The [base self-assessment](../tools/cssf-base-self-assessment.html) scores Yes or No only. Points equal the control weight for a Yes. The score is earned points divided by possible points. Any Tier 1 No caps the score at 60.
