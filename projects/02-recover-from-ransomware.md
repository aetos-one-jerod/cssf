---
title: "Project 2: Recover from ransomware"
slug: 02-recover-from-ransomware
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 2: Make sure you recover from a ransomware attack

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| DA1, UP2, UP4 | UP3, GV2 | S1, S3, S5 | PRJ-04, PRJ-07 |

## What you do

Store copies of critical data out of reach of anyone inside your network, including an attacker using a stolen administrator account. Back up the systems running your logins and your virtual servers too, and protect the backup system with its own separate logins. List the systems, data, and vendors each critical part of the business depends on. Set a target for how fast each critical part must be running again. Test a full restore once a year and time the result against the target.

## Why

Ransomware groups now go after backups first to block your recovery. Veeam 2026 found only 28% of organizations hit by ransomware or data encryption fully recovered their data. In the same study, 90% of security leaders felt confident of recovering on time.

## What your IT team calls this

Immutable or offline backups covering identity and virtualization management, a dependency map, and a recovery time objective proven by test.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [DA1](../learn/areas/data.md#da1) | Primary | Backups of critical data, systems, identity services, and virtualization management | 10 | Tier 1 |
| [UP2](../learn/areas/uptime.md#up2) | Primary | Recovery time and recovery point objectives, proven by test | 9 | Tier 1 |
| [UP4](../learn/areas/uptime.md#up4) | Primary | Process to system to vendor dependency mapping | 7 | Tier 2 |
| [UP3](../learn/areas/uptime.md#up3) | Supporting | Manual workarounds and degraded-mode operating procedures | 7 | Tier 2 |
| [GV2](../learn/areas/govern.md#gv2) | Supporting | Risk appetite, business impact tiering, and downtime tolerance | 8 | Tier 2 |

## Evidence to demand

- **DA1.** Immutable or offline design, separate credential domain for backup infrastructure, last full scope restore test date and measured duration, backup of identity and virtualization management planes, restore success rate.
- **UP2.** RTO and RPO per critical process, last full scope test date, measured restore duration against target, scope of what was restored, gap register with owners.
- **UP4.** Dependency map per critical process, recovery sequencing order derived from the map, identity and authentication dependencies identified, vendor dependencies reconciled to PA4, last refresh date.

## Questions to ask your IT team or vendor

- Which systems fall inside backup scope? Do the backups include identity services and virtualization management?
- Does any administrator account hold rights to delete or encrypt a backup?
- When was the last full-scope restore, and how long did the restore take against the target?
- Who holds the credentials to the backup system?
- When did we last update the map of what each critical process depends on?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Rank your critical processes. Use the critical processes worksheet.
- [ ] List the systems, data, identities, and vendors each critical process depends on. Use the supporting systems and critical vendors columns of the worksheet.
- [ ] Set a recovery time target for each critical process.
- [ ] List what the backups cover: data, systems, identity services, and virtualization management.
- [ ] Add one backup copy beyond the reach of any administrator account.

**Days 31 to 60**

- [ ] Give the backup system separate credentials and strong sign-in.
- [ ] Turn on immutability or keep an offline copy.
- [ ] Restore one critical system to an isolated location. Time the restore.

**Days 61 to 90**

- [ ] Run a full-scope restore for your top critical process. Compare the time with the target.
- [ ] Log the gap and the fix list in the restore test log.
- [ ] Schedule the next full test inside 180 days.

## Done when

- A protected copy exists outside administrator reach.
- A full-scope restore ran inside the last 12 months.
- The measured recovery time is at or under the target.
- Every critical process has a dependency map updated inside the last 12 months.

## Common pitfalls

- Backups share credentials with production.
- Testing a single file restore and calling the test complete.
- Setting no recovery time target.
- Assuming a SaaS vendor backs up your data.
- Setting recovery targets without knowing which systems and vendors each process needs.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-04: Immutable Backup and Proven Recovery Time

**Objective.** Keep backups attackers cannot reach and prove recovery inside stated RTO.

**Scope.** Offline or immutable backups for critical data, systems, identity services, and virtualization management. Separate backup credentials. Backup integrity checks before restore. Full-scope restore tests per critical process with measured RTO recorded.

**Key deliverables.**

- Immutable backup architecture
- Separate backup admin identities
- Backup integrity verification
- Full-scope restore test report with measured RTO

**Success metrics.** Days since full-scope restore test under 180. Measured RTO against target at or under 1.0.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IT operations lead | Phase 1 | 3 to 8 | PRJ-07 | 100K to 500K | $122,500 | $57,000 | $293,500 | 220 | Medium |

**Cost basis.** Labor at 100 hours plus 0.42 per employee. Hardened immutable repository at $45,000 one time. Run covers backup software uplift, cloud vault copy at about $14 per TB per month for 40 TB, and an annual full-scope restore test.

**Ways to lower cost.** Keep the existing backup software and add immutability. Test restores for the top critical processes first.

### PRJ-07: Business Impact Analysis, Risk Appetite, and Risk Register (shared with another project)

**Objective.** Tier business processes by downtime tolerance and cost per day so security spend follows business impact.

**Scope.** Critical Processes inventory per CSSF. Business impact analysis with RTO and RPO per process. Risk appetite and tolerance statements. Standard risk scoring method. Risk register tied to ERM. Process to system, data, identity, and vendor dependency map. Insurance limits and BI waiting period checked against modelled loss.

**Key deliverables.**

- Critical Processes tab completed
- BIA with RTO and RPO per process
- Board-approved risk appetite statement
- Risk scoring method
- Risk register with treatment plans
- Dependency map
- Insurance adequacy memo

**Success metrics.** Critical asset gap under 5 points. Dependency map refreshed annually.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COO with named cyber executive | Phase 1 | 1 to 4 | PRJ-11 | 25K to 100K | $61,500 | $15,400 | $107,700 | 150 | Low |

**Cost basis.** Ten consultant hours per critical process workshop plus 126 hours for risk method, register, dependency map, and insurance memo. Run is a 25 percent annual refresh.

**Ways to lower cost.** Run the revenue-impact calculation once and reuse the result for BIA, risk register, and insurance sizing.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Lock down every login](01-lock-down-every-login.md) | [All ten projects](README.md) | [Next: Fix the flaws attackers use now](03-fix-the-flaws-attackers-use.md)
