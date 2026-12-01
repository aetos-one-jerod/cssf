---
title: "Critical processes worksheet"
slug: critical-processes
category: learn
tags:
  - cssf
  - business-impact
  - downtime
last_reviewed: 2026-12-01
---

# Critical processes worksheet

Fill this in before you score anything else. The worksheet defines the critical-asset column, answers PA4 and UP3, and turns the framework output into dollars. Ten rows is the target, not twenty.

Use the [template](../templates/critical-processes.csv) or the Critical Processes tab in the workbook.

| Column | What to enter |
| --- | --- |
| Business process | The process, for example order to cash |
| Process owner | The executive who owns the process |
| Revenue or cost at risk per day | Dollars per day when the process stops |
| Max tolerable downtime | Hours the business will tolerate |
| Demonstrated RTO | Hours measured in a test, not an estimate |
| Gap | Demonstrated RTO minus tolerable downtime |
| Supporting systems | Applications, databases, identity systems |
| Critical vendors | Vendors the process needs |
| Single point of failure | Y or N |
| Manual workaround exists | Y or N |
| Last workaround exercise | Date, or Never exercised |
| Cost of a five-day outage | Daily exposure times five |

## How to read the worksheet

A positive gap means your tested recovery time already exceeds what the business will tolerate. The gap is the most useful number in the workbook. Check the gap against the business interruption waiting period under GV4.

Any row marked Y for single point of failure and N for manual workaround is an unmitigated disruption exposure. Count those rows and carry the count into PA4 and UP3.

The five-day figure is a planning figure drawn from ransomware recovery experience, not a prediction. Replace the figure with your own if you hold better data.
