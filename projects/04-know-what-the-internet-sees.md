---
title: "Project 4: Know what the internet sees of your business"
slug: 04-know-what-the-internet-sees
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 4: Know what the internet sees of your business

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| NW1, NW5, DV4 | GV3, NW3, DV2 | S1, S6 | PRJ-03, PRJ-06 |

## What you do

Run a scan from outside your network to list every system reachable from the internet. Close anything without a business reason to be exposed. Replace firewalls, remote access gear, and routers no longer supported by the maker. Test every public application and API, including partner, broker, employee, and test systems, for flaws letting outsiders read other people's records, and limit how fast and how much data anyone pulls out.

## Why

VulnCheck attributes 42.5% of flaws exploited in 2025 to network equipment past or near the end of manufacturer support. GreyNoise measures the gap between public disclosure of a flaw and attacks on internet-facing equipment in hours, not weeks. In 2026, AI agents took personal data on about 67,000 people from Korean financial firms through loan-broker, employee, and sales-support portals, while core banking held.

## What your IT team calls this

External attack surface scanning and retirement of end-of-life edge devices, plus application authorization testing and API abuse controls.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [NW1](../learn/areas/networks.md#nw1) | Primary | Internet facing systems, edge devices, and remote management interfaces | 9 | Tier 1 |
| [NW5](../learn/areas/networks.md#nw5) | Primary | Internet facing and business critical applications, SaaS, APIs, and partner, customer, and employee portals | 9 | Tier 1 |
| [DV4](../learn/areas/devices.md#dv4) | Primary | End of life operating systems, applications, and edge hardware | 7 | Tier 2 |
| [GV3](../learn/areas/govern.md#gv3) | Supporting | Single authoritative inventory of hardware, software, cloud, SaaS, data stores, and identities | 9 | Tier 1 |
| [NW3](../learn/areas/networks.md#nw3) | Supporting | Wired, wireless, cloud, remote, guest, vendor, and OT traffic | 7 | Tier 2 |
| [DV2](../learn/areas/devices.md#dv2) | Supporting | Operating systems, applications, and server and cloud workloads | 9 | Tier 1 |

## Evidence to demand

- **NW1.** External attack surface scan output dated within 90 days, delta count against the prior scan, exposed service list with owner and justification, confirmation RDP and management ports are closed or gated.
- **NW5.** Inventory of every internet-facing application and API reconciled to GV3, including partner, broker, employee mobile, sales-support, and pre-production systems, authenticated authorization testing results within 12 months covering IDOR, authentication bypass, and missing API authentication, rate limits and records-per-session alerts on login, search, and record endpoints, response field minimization, generic error messages to unauthenticated users, secret scan of shipped JavaScript, application scan reports, authenticated testing coverage, remediation SLAs by severity, secure development standard.
- **DV4.** Inventory with support end dates, retirement schedule with budget attached, isolation controls for anything past end of life, count of end of life systems reachable from the internet.

## Questions to ask your IT team or vendor

- When was the last external scan, and who ran the scan?
- How many exposed services have no owner?
- Which firewalls, VPN appliances, and routers are past or near end of support?
- Does any management interface answer on the public internet?
- Which public applications had an authorization test in the last 12 months?
- How many records does one session pull before anyone gets an alert?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Run an external scan of every public address and domain you own.
- [ ] Reconcile the scan against your inventory. Name an owner and a reason for every exposed system.
- [ ] Close remote desktop and management interfaces open to the internet.
- [ ] List every public application and API, including partner, broker, employee mobile, and test systems.

**Days 31 to 60**

- [ ] Replace or isolate firewalls, remote access gear, and routers past manufacturer support.
- [ ] Schedule replacement for gear near end of support.
- [ ] Test each public application for authorization flaws: one user reading another user's records, logins bypassed, APIs answering with no login.
- [ ] Put rate limits and records-per-session alerts on login, search, and record pages.

**Days 61 to 90**

- [ ] Repeat the scan. Report the change against the prior scan.
- [ ] Add cloud and SaaS subdomains to the scan scope.
- [ ] Put the quarterly scan on the calendar.

## Done when

- Every exposed system has an owner and a reason.
- No unsupported edge device faces the internet.
- A quarterly scan reports the delta.
- Every public application and API passed an authorization test inside 12 months and carries rate limits.

## Common pitfalls

- Scanning only the address ranges you remember.
- Skipping cloud and SaaS subdomains.
- Reporting the total instead of the change.
- Leaving an unsupported device in place because the device still works.
- Treating a clean vulnerability scan as proof an application checks who sees what.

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

### PRJ-06: Authoritative Asset, Data Flow, and Lifecycle Inventory

**Objective.** Build one authoritative inventory of hardware, software, cloud, SaaS, data stores, identities, and AI tools with owner and criticality.

**Scope.** Discovery across on-premises, cloud, and SaaS. Single system of record with named owner and criticality tier per asset. Network data flow diagrams. Supplier service inventory. End-of-life tracking for operating systems, applications, and edge devices. Unmanaged AI tool discovery.

**Key deliverables.**

- Asset system of record
- Owner and criticality per asset
- Data flow diagrams
- Supplier service inventory
- End-of-life register with retirement dates
- AI tool inventory

**Success metrics.** Percent of assets with named owner and tier at 100. Inventory count reconciles with EDR and scanner counts.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IT operations lead | Phase 1 | 1 to 6 | PRJ-07 | 25K to 100K | $65,000 | $31,000 | $158,000 | 200 | Low |

**Cost basis.** Discovery configuration, data flow diagrams, and tiering at 150 hours plus 0.18 per employee. Run is $30 per asset per year for discovery tooling plus upkeep. Tooling price is an analyst estimate.

**Ways to lower cost.** Reuse EDR, Intune, and Entra inventories as sources. Buy discovery tooling only for gaps.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Fix the flaws attackers use now](03-fix-the-flaws-attackers-use.md) | [All eight projects](README.md) | [Next: Stop payment fraud and executive impersonation](05-stop-payment-fraud.md)
