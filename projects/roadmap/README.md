# NIST CSF 2.0 CSSF roadmap

`nist-csf2-cssf-roadmap.csv` is a 16-project roadmap with one row for each project and NIST CSF 2.0 subcategory pair. The file has 128 rows and 53 columns.

## What the columns hold

| Group | Columns |
| --- | --- |
| Project | ID, name, priority rank and level, objective, scope, key deliverables, success metrics, owner role, dependencies |
| Timing | Phase, planned start and end month, duration, planned quarters |
| Cost | Cost band, implementation cost, annual run cost, three-year cost for 500, 250, and 1,000 employees, internal effort hours, confidence, cost basis, ways to lower cost |
| CSSF | Primary and supporting controls, areas, highest tier, Tier 1 count, floor rule impact, headroom, loss scenarios, verification target |
| NIST CSF 2.0 | Function, category, subcategory, subcategory text, mapping type (Primary or Supporting) |
| Tracking | Control status, project status, percent complete, actual dates, notes |

## How the ten critical projects map

| Critical project | Roadmap project |
| --- | --- |
| Prerequisite: name an executive owner | PRJ-11 |
| 1. Lock down every login | PRJ-01 |
| 2. Recover from ransomware | PRJ-04, PRJ-07 |
| 3. Fix the flaws attackers use | PRJ-03, PRJ-09 |
| 4. Know what you own and what the internet sees | PRJ-03, PRJ-06 |
| 5. Stop payment fraud | PRJ-08, PRJ-05 |
| 6. Watch around the clock | PRJ-05, PRJ-14 |
| 7. Control what vendors reach | PRJ-02, PRJ-01 |
| 8. Rehearse your response | PRJ-13, PRJ-07 |
| 9. Test every app and portal you put online | PRJ-03 |
| 10. Find your sensitive data and close extra access | PRJ-15, PRJ-01 |

PRJ-01 and PRJ-03 serve three critical projects each. PRJ-05 and PRJ-07 serve two each. Count the cost of a shared roadmap project once.

The roadmap ranks PRJ-15 at P3, Phase 3, because PRJ-15 holds no Tier 1 control. Project 10 pulls the discovery scan and access cleanup forward into the first 90 days and leaves encryption and loss prevention tooling on the PRJ-15 schedule. The access review and key work in Project 10 belongs to PRJ-01, a Phase 1 project.

## Read the cost figures with care

The estimates assume a reference organization of 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, and a Microsoft 365 E3 baseline. Pricing date: 2026-11-19. The figures rank effort and cost. They are not quotes. Replace the figures with real quotes as soon as you have them.

[Back to the projects](../README.md)
