---
title: "Project 3: Fix the flaws attackers use now"
slug: 03-fix-the-flaws-attackers-use
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 3: Fix the flaws attackers use right now

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| DV2, DV3 | DV4, DV5 | S1, S3, S4 | PRJ-03, PRJ-09 |

## What you do

Install security updates on a fixed schedule, starting with flaws criminals already use in active attacks. Fix or shield internet-facing flaws within 48 hours when they appear on the federal watch list or have public attack code. Track every fix to completion, because a partial fix leaves the exploited system open. Set every computer and server to a published secure configuration, and check for changes from the standard.

## Why

Exploiting known software flaws is now the top way attackers break in, at 31% of breaches in the 2026 Verizon Data Breach Investigations Report. The same report found only 26% of actively exploited flaws on the federal government's watch list were fully fixed in 2025. CrowdStrike found 88% of exploitation of flaws with public attack code came within 48 hours of the code's release in the first half of 2026.

## What your IT team calls this

Patching against the CISA Known Exploited Vulnerabilities catalog, a free federal list, and hardening to CIS Benchmarks, a free set of configuration standards.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [DV2](../learn/areas/devices.md#dv2) | Primary | Operating systems, applications, and server and cloud workloads | 9 | Tier 1 |
| [DV3](../learn/areas/devices.md#dv3) | Primary | Server, workload, cloud, and identity system configuration | 7 | Tier 2 |
| [DV4](../learn/areas/devices.md#dv4) | Supporting | End of life operating systems, applications, and edge hardware | 7 | Tier 2 |
| [DV5](../learn/areas/devices.md#dv5) | Supporting | Change, release, third-party agent and firmware updates, and your own build pipelines and customer-facing pages | 6 | Tier 3 |

## Evidence to demand

- **DV2.** Percent of KEV entries fully remediated, median days to full remediation, count of partially remediated CVEs, patch SLA by severity, cloud workload scan coverage. Percent of internet-facing KEV or public-exploit flaws fixed or virtually patched within 48 hours.
- **DV3.** Baseline standard in use, CIS-CAT or OpenSCAP scores by system class, drift detection results and mean time to correct, cloud security posture findings.

## Questions to ask your IT team or vendor

- What is the written window for KEV items?
- What percent of KEV items did we fully remediate last quarter?
- What percent of internet-facing KEV or public-exploit flaws got a fix or virtual patch inside 48 hours?
- Which systems have no hardening baseline?
- Who reviews drift, and how often?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Match the CISA Known Exploited Vulnerabilities catalog against the master list from Project 4.
- [ ] Set a written patch window. Internet-facing systems with a KEV match or public attack code get 48 hours to a fix or a virtual patch.
- [ ] Name one owner for each platform: endpoints, servers, network gear, cloud, applications.
- [ ] Pick the CIS Benchmark for each platform.

**Days 31 to 60**

- [ ] Fix every KEV match on internet-facing systems.
- [ ] Build new systems from the approved baseline.
- [ ] Start a weekly drift report.

**Days 61 to 90**

- [ ] Report KEV remediation rate and median days to fix.
- [ ] Extend baselines to servers, cloud workloads, and identity systems.
- [ ] Stage vendor and agent updates in rings with a rollback path.

## Done when

- KEV items reach full remediation above 90 percent inside the window.
- Internet-facing KEV or public-exploit flaws get a fix or virtual patch inside 48 hours, and median fix time elsewhere stays under 14 days.
- Every platform has a baseline and a drift report.

## Common pitfalls

- Ranking by severity score alone and skipping KEV.
- Skipping firewalls, VPN gear, and firmware.
- Counting a scan as a fix.
- Pushing patches with no rollback.
- Closing a ticket when only part of the affected systems got the fix.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-03: Exposure, Vulnerability, and Application Security Management (shared with another project)

**Objective.** Find and close exploitable exposure fast, starting with internet-facing systems and CISA KEV items.

**Scope.** Quarterly external attack surface scan. Removal of exposed RDP and management interfaces. Risk-based patching with KEV SLA. Full remediation measurement. Application, SaaS, and API vulnerability management. Secure development requirements for built software. Vulnerability disclosure process. Retirement or isolation of end-of-life systems.

**Key deliverables.**

- External attack surface baseline and quarterly delta
- Exposed services closed
- Patch SLA with KEV tier
- Scanner coverage of all assets
- Secure SDLC standard
- Vulnerability disclosure policy
- End-of-life retirement plan

**Success metrics.** KEV full remediation above 90 percent within SLA. Internet-facing KEV or public-exploit flaws fixed or virtually patched within 48 hours. Median days to KEV remediation under 14 elsewhere. Authorization test of every public application and API inside 12 months.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IT operations lead | Phase 1 | 2 to 10 | PRJ-06 | 100K to 500K | $110,000 | $61,500 | $294,500 | 240 | Medium |

**Cost basis.** Scanner at $25 per asset per year, external attack surface monitoring, web app scanner, and annual penetration test. Year one adds a baseline penetration test and an end-of-life replacement allowance of $60 per employee.

**Ways to lower cost.** Bundle external attack surface monitoring with the vendor risk platform. Time the penetration test to meet the insurer requirement in the same cycle.

### PRJ-09: Secure Configuration, Change Control, and Remote Device Hardening

**Objective.** Apply hardening baselines, control change, and secure remote devices.

**Scope.** CIS Benchmark baselines for devices, servers, cloud workloads, and identity systems. Drift detection. Change and exception management. Staged rollout with rollback for vendor agent, firmware, and application updates, including MSP pushes. Application allowlisting. Remote device enrollment, full disk encryption, and secure media disposal.

**Key deliverables.**

- Approved baselines
- Drift reports
- Change and exception register
- Staged update ring standard
- Allowlisting policy
- Remote device standard with MDM and FDE

**Success metrics.** Unplanned outages caused by change trending to zero. Baseline compliance tracked monthly.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IT operations lead | Phase 3 | 7 to 12 | PRJ-06, PRJ-03 | 25K to 100K | $70,000 | $15,000 | $115,000 | 220 | Low |

**Cost basis.** Baselines delivered through Intune and group policy already licensed in Microsoft 365 E3. Labor at 200 hours plus 0.16 per employee. Run is 60 hours of drift and change review.

**Ways to lower cost.** Stage CIS Level 1 baselines first. Audit-mode allowlisting avoids a separate tool.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Recover from ransomware](02-recover-from-ransomware.md) | [All ten projects](README.md) | [Next: Know what you own and what the internet sees](04-know-what-the-internet-sees.md)
