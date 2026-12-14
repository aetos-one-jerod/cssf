---
title: "The ten critical projects"
slug: critical-projects
category: projects
tags:
  - cssf
  - security-roadmap
  - ransomware
  - cyber-resilience
last_reviewed: 2026-12-14
---


# The ten critical projects

These ten projects close the gaps behind long, costly business disruptions. Each project maps to CSSF controls, loss scenarios, and a project in the NIST CSF 2.0 CSSF roadmap. Start with the prerequisite. None of the ten projects moves forward without a named owner. Projects 9 and 10 joined the list in version 2.1, after the ARTEX stress test found application testing and service account keys were the two controls the attacks relied on most.

![The ten critical projects mapped to CSSF areas and loss scenarios](../assets/critical-projects.png)

## At a glance

| # | Project | Primary CSSF controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- | --- |
| Prerequisite | [Name an executive owner](00-name-an-executive-owner.md) | GV1 | None | PRJ-11 |
| 1 | [Lock down every login](01-lock-down-every-login.md) | ID1, ID2 | S1, S2, S4, S6 | PRJ-01 |
| 2 | [Recover from ransomware](02-recover-from-ransomware.md) | DA1, UP2, UP4 | S1, S3 | PRJ-04, PRJ-07 |
| 3 | [Fix the flaws attackers use now](03-fix-the-flaws-attackers-use.md) | DV2, DV3 | S1, S4 | PRJ-03, PRJ-09 |
| 4 | [Know what you own and what the internet sees](04-know-what-the-internet-sees.md) | NW1, DV4, GV3 | S1, S6 | PRJ-03, PRJ-06 |
| 5 | [Stop payment fraud and executive impersonation](05-stop-payment-fraud.md) | DA4, NW2, PE1 | S1, S2 | PRJ-08, PRJ-05 |
| 6 | [Watch for attacks around the clock](06-watch-around-the-clock.md) | UP1, DV1, NW4 | S1, S4, S5, S6 | PRJ-05, PRJ-14 |
| 7 | [Control what your vendors reach](07-control-what-vendors-reach.md) | PA2, PA1, PA4 | S3 | PRJ-02, PRJ-01 |
| 8 | [Rehearse your response before you need one](08-rehearse-your-response.md) | PE2, UP5, GV4 | S1, S2, S3 | PRJ-13, PRJ-07 |
| 9 | [Test every app and portal you put online](09-test-every-app-and-portal.md) | NW5 | S6 | PRJ-03 |
| 10 | [Find your sensitive data and close extra access](10-find-your-sensitive-data.md) | DA3, ID3, PE3 | S1, S4, S5, S6 | PRJ-15, PRJ-01 |

## Tier 1 coverage

The twelve Tier 1 controls carry the floor rule. All twelve appear as a primary control in at least one project: GV3, ID1, ID2, ID3, DV1, DV2, NW1, NW5, DA1, PA1, UP1, UP2. 

## How to plan the ten projects

1. Name the executive owner and sign the [delegation memo](templates/executive-owner-authority-memo.md).
2. Fill the [critical processes worksheet](../templates/critical-processes.csv). The worksheet defines the critical asset column and the cost of a five-day outage.
3. Score the CSSF with the [workbook](../workbook/README.md) or the [base self-assessment](../tools/cssf-base-self-assessment.html). Start with every Tier 1 control scored No, under 50 percent coverage, or resting on assertion.
4. Open the [projects planner](templates/projects-planner.csv). Assign an owner, a start date, and a due date to each project.
5. Work each project through its 30, 60, and 90 day plan. Keep the evidence each page lists.
6. Report monthly on the Tier 1 controls and quarterly to the board or sponsor with the [board report template](../templates/board-report.md).

## Planning resources

| Resource | Use |
| --- | --- |
| [Project charter](templates/project-charter.md) | One page for each project: goal, owner, scope, budget, metrics, risks |
| [Projects planner](templates/projects-planner.csv) | Track owner, dates, budget, and status for all eleven items |
| [Executive owner authority memo](templates/executive-owner-authority-memo.md) | Written authority to isolate systems during an attack |
| [Identity hardening checklist](templates/identity-hardening-checklist.md) | Project 1 working checklist |
| [Recovery plan worksheet](templates/recovery-plan-worksheet.md) | Project 2 recovery targets and test plan |
| [KEV patch tracker](templates/kev-patch-tracker.csv) | Project 3 exploited vulnerability tracking |
| [Asset master list](templates/asset-master-list.csv) | Project 4 devices, applications, cloud services, and accounts with owners |
| [External exposure register](templates/external-exposure-register.csv) | Project 4 exposed systems and end-of-life edge devices |
| [Payment verification procedure](templates/payment-verification-procedure.md) | Project 5 callback and dual approval procedure |
| [Monitoring and response worksheet](templates/monitoring-and-response-worksheet.md) | Project 6 coverage, authority, and call test |
| [Vendor access register](templates/vendor-access-register.csv) | Project 7 vendor accounts and access paths |
| [Tabletop exercise kit](templates/tabletop-exercise-kit.md) | Project 8 three scenarios with injects and decision prompts |
| [Application register](templates/application-register.csv) | Project 9 public applications, logins, testing, and abuse controls |
| [Data and access review checklist](templates/data-and-access-review-checklist.md) | Project 10 sensitive data, ghost accounts, offboarding, keys, and AI tools |
| [NIST CSF 2.0 CSSF roadmap](roadmap/README.md) | The 16-project roadmap with cost bands and subcategory mapping |

## Planning estimates

Each project page shows estimates from the roadmap for a reference organization of 500 employees with Microsoft 365 E3. Treat the figures as planning inputs for ranking, not quotes. Replace the figures with real quotes as soon as you have them. See the [roadmap notes](roadmap/README.md).

[Back to the index](../README.md)
