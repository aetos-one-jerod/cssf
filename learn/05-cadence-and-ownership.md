---
title: "CSSF cadence and ownership"
slug: cadence-and-ownership
category: learn
tags:
  - cssf
  - metrics
  - governance
last_reviewed: 2026-12-14
---


# Cadence and ownership

A static annual questionnaire is a lagging indicator by design. The indicators below refresh between assessments, and each indicator has an owner.

## Assessment cadence

| Activity | Frequency | Scope |
| --- | --- | --- |
| Full assessment | Annual | All 38 controls, with evidence review. Sets the baseline. |
| Leading indicator refresh | Quarterly | The indicator table below. Trend matters more than level. |
| Tier 1 control check | Monthly | Twelve controls only. Coverage and verification status. |
| External attack surface scan | Quarterly | Feeds NW1. Report the delta against the prior scan, not the total. |
| Board or sponsor reporting | Quarterly | Reported readiness, critical asset gap, weakest scenario, and the Tier 1 failing count. |
| Scenario re-scoring | Semi-annual | Or immediately after any material change to vendors, architecture, or the critical process list. |

## Leading indicators

| Indicator | Control | How measured | Frequency | Target | Owner |
| --- | --- | --- | --- | --- | --- |
| EDR coverage | DV1 | Agents deployed divided by GV3 inventory count | Monthly | 100 percent | Security operations |
| KEV full remediation rate | DV2 | Percent of CISA KEV items fully remediated | Monthly | Above 90 percent within SLA | IT operations |
| Median days to full KEV remediation | DV2 | Scanner survival curve | Monthly | 48 hours for internet facing KEV or public exploit, under 14 days median otherwise | IT operations |
| Phishing-resistant enrollment | ID1 | Percent of admins and remote users on FIDO2 or certificate auth | Monthly | 100 percent of admins | Identity owner |
| Standing privileged accounts | ID2 | Count of accounts with standing admin | Monthly | Trending to zero | Identity owner |
| Mean time to detect | UP1 | Detection timestamp minus first attacker action | Per incident | Under 24 hours | Detection provider |
| Mean time to contain | UP1 | Containment timestamp minus detection | Per incident | Under 4 hours | Detection provider |
| Out of hours escalation test | UP1 | Unannounced call test outside business hours | Quarterly | Response inside contracted SLA | Security operations |
| Days since full scope restore test | UP2 | Calendar days | Monthly | Under 180 | IT operations |
| Measured RTO against target | UP2 | Tested restore duration divided by target | Per test | At or under 1.0 | IT operations |
| Tier 1 vendors under continuous monitoring | PA1 | Monitored divided by tier 1 count | Quarterly | 100 percent | Vendor risk owner |
| Vendor single points of failure without a fallback | PA4 | Count from the Critical Processes tab | Quarterly | Trending to zero | COO |
| Phishing and vishing report rate | PE1 | Reported divided by delivered simulations | Quarterly | Above 40 percent reporting | Awareness owner |
| Days since executive tabletop | PE2 | Calendar days | Quarterly | Under 180 | Named GV1 owner |
| Unplanned outages caused by change | DV5 | Count in trailing 12 months | Quarterly | Trending to zero | IT operations |
| Coverage gap on critical assets | GV2 | Enterprise readiness minus critical asset readiness | Quarterly | Under 5 points | Named GV1 owner |

The framework owner is the named GV1 executive. Indicator owners are accountable for the number, not for the outcome. If an indicator has no owner, delete the indicator rather than carrying the indicator unfilled.

Report each trend as improving, flat, or worsening. Three consecutive flat quarters on a Tier 1 indicator is a funding conversation, not a status update.

Track the indicators with the [leading indicators template](../templates/leading-indicators.csv). Report to the board or sponsor with the [board report template](../templates/board-report.md).

[Back to the learning index](00-start-here.md)
