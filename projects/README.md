---
title: "The eight critical projects"
slug: critical-projects
category: projects
tags:
  - cssf
  - security-roadmap
  - ransomware
  - cyber-resilience
last_reviewed: 2026-12-14
---


# The eight critical projects

These eight projects close the gaps behind long, costly business disruptions. Each project maps to CSSF controls, loss scenarios, and a project in the NIST CSF 2.0 CSSF roadmap. Start with the prerequisite. None of the eight projects moves forward without a named owner.

![The eight critical projects mapped to CSSF areas and loss scenarios](../assets/eight-projects.png)

## At a glance

| # | Project | Primary CSSF controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- | --- |
| Prerequisite | [Name an executive owner](00-name-an-executive-owner.md) | GV1 | None | PRJ-11 |
| 1 | [Lock down every login](01-lock-down-every-login.md) | ID1, ID2 | S1, S2, S4, S6 | PRJ-01 |
| 2 | [Recover from ransomware](02-recover-from-ransomware.md) | DA1, UP2 | S1 | PRJ-04 |
| 3 | [Fix the flaws attackers use now](03-fix-the-flaws-attackers-use.md) | DV2, DV3 | S1, S4 | PRJ-03, PRJ-09 |
| 4 | [Know what the internet sees of your business](04-know-what-the-internet-sees.md) | NW1, NW5, DV4 | S1, S6 | PRJ-03, PRJ-06 |
| 5 | [Stop payment fraud and executive impersonation](05-stop-payment-fraud.md) | DA4, NW2, PE1 | S1, S2 | PRJ-08, PRJ-05 |
| 6 | [Watch for attacks around the clock](06-watch-around-the-clock.md) | UP1, DV1, NW4 | S1, S4, S5, S6 | PRJ-05, PRJ-14 |
| 7 | [Control what your vendors reach](07-control-what-vendors-reach.md) | PA2, PA1 | S3 | PRJ-02, PRJ-01 |
| 8 | [Rehearse your response before you need one](08-rehearse-your-response.md) | PE2, UP5 | S1, S2 | PRJ-13 |

## Tier 1 coverage

The twelve Tier 1 controls carry the floor rule. 10 of the twelve appear as a primary control in at least one project: ID1, ID2, DV1, DV2, NW1, NW5, DA1, PA1, UP1, UP2. The remaining Tier 1 controls (GV3, ID3) appear as supporting controls. 

GV3, ID3 needs its own work. The authoritative inventory comes from roadmap project PRJ-06, which feeds Project 4 and every coverage number in the workbook. Plan the inventory alongside Project 4.

## How to plan the eight projects

1. Name the executive owner and sign the [delegation memo](templates/executive-owner-authority-memo.md).
2. Fill the [critical processes worksheet](../templates/critical-processes.csv). The worksheet defines the critical asset column and the cost of a five-day outage.
3. Score the CSSF with the [workbook](../workbook/README.md) or the [base self-assessment](../tools/cssf-base-self-assessment.html). Start with every Tier 1 control scored No, under 50 percent coverage, or resting on assertion.
4. Open the [eight projects planner](templates/eight-projects-planner.csv). Assign an owner, a start date, and a due date to each project.
5. Work each project through its 30, 60, and 90 day plan. Keep the evidence each page lists.
6. Report monthly on the Tier 1 controls and quarterly to the board or sponsor with the [board report template](../templates/board-report.md).

## Planning resources

| Resource | Use |
| --- | --- |
| [Project charter](templates/project-charter.md) | One page for each project: goal, owner, scope, budget, metrics, risks |
| [Eight projects planner](templates/eight-projects-planner.csv) | Track owner, dates, budget, and status for all nine items |
| [Executive owner authority memo](templates/executive-owner-authority-memo.md) | Written authority to isolate systems during an attack |
| [Identity hardening checklist](templates/identity-hardening-checklist.md) | Project 1 working checklist |
| [Recovery plan worksheet](templates/recovery-plan-worksheet.md) | Project 2 recovery targets and test plan |
| [KEV patch tracker](templates/kev-patch-tracker.csv) | Project 3 exploited vulnerability tracking |
| [External exposure register](templates/external-exposure-register.csv) | Project 4 exposed systems and end-of-life edge devices |
| [Payment verification procedure](templates/payment-verification-procedure.md) | Project 5 callback and dual approval procedure |
| [Monitoring and response worksheet](templates/monitoring-and-response-worksheet.md) | Project 6 coverage, authority, and call test |
| [Vendor access register](templates/vendor-access-register.csv) | Project 7 vendor accounts and access paths |
| [Tabletop exercise kit](templates/tabletop-exercise-kit.md) | Project 8 three scenarios with injects and decision prompts |
| [NIST CSF 2.0 CSSF roadmap](roadmap/README.md) | The 16-project roadmap with cost bands and subcategory mapping |

## Planning estimates

Each project page shows estimates from the roadmap for a reference organization of 500 employees with Microsoft 365 E3. Treat the figures as planning inputs for ranking, not quotes. Replace the figures with real quotes as soon as you have them. See the [roadmap notes](roadmap/README.md).

[Back to the index](../README.md)
