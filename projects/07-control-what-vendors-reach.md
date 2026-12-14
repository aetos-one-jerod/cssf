---
title: "Project 7: Control what your vendors reach"
slug: 07-control-what-vendors-reach
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 7: Control what your vendors reach

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| PA2, PA1, PA4 | PA5, ID1, ID3 | S1, S2, S3, S4, S5, S6 | PRJ-02, PRJ-01 |

## What you do

List every outside company with access to your systems, including your IT provider, software vendors, and consultants. Give each one access only to what the job requires. Require the same strong sign-in as Project 1. Remove access the day the work ends, and review the list on a set schedule. Treat backup and management apps holding company-wide access to email and files as privileged accounts, and remove old app connections nobody uses. For each vendor whose failure would stop a critical process, write and test a backup plan.

## Why

The 2026 Verizon report found an outside company involved in 55% of breaches at organizations under 1,000 employees. The same report found only 23% of those outside companies fully fixed weak or missing MFA on their cloud accounts. In October 2026, attackers used the ConnectWise Cloud Backup app's own access to sign in to 173 Microsoft 365 tenants, and the backup service went offline for days.

## What your IT team calls this

Third-party access management, least privilege, and vendor concentration planning.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [PA2](../learn/areas/partnerships.md#pa2) | Primary | Vendor access to your systems, data, and accounts, including backup and management apps | 8 | Tier 2 |
| [PA1](../learn/areas/partnerships.md#pa1) | Primary | Vendors, SaaS platforms, managed providers, and development partners | 9 | Tier 1 |
| [PA4](../learn/areas/partnerships.md#pa4) | Primary | Vendor concentration and single points of failure | 8 | Tier 2 |
| [PA5](../learn/areas/partnerships.md#pa5) | Supporting | Contractual notification, restoration, and audit terms | 7 | Tier 2 |
| [ID1](../learn/areas/identities.md#id1) | Supporting | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins | 9 | Tier 1 |
| [ID3](../learn/areas/identities.md#id3) | Supporting | User, service, and machine accounts, API keys, app secrets, and OAuth tokens | 9 | Tier 1 |

## Evidence to demand

- **PA2.** Vendor access inventory, least privilege scoping per vendor, authentication method on vendor accounts, access expiry dates, offboarding records with dates, OAuth and SaaS-to-SaaS integration review. Consent scopes for every backup and management app, dormant consent removal records, and sign-in alerts for vendor apps from unexpected networks.
- **PA1.** Tiered vendor inventory reconciled to spend and to system access, percent of tier 1 vendors under continuous monitoring, SOC 2 or equivalent with scope and exceptions read rather than filed, evidence of vendor patching timelines.
- **PA4.** Critical process to vendor map from the Critical Processes tab, list of single points of failure with no alternative, documented fallback or exit plan per item, last exit or failover test date, contractual data portability terms.

## Questions to ask your IT team or vendor

- Which vendors reach production systems or sensitive data?
- Which vendor accounts hold standing administrator rights?
- Which vendors lack strong sign-in on their cloud accounts?
- How fast must each critical vendor tell us about a breach?
- Which vendor apps hold company-wide access to our email, files, or directory, and who reviews the list?
- Which vendors would stop a critical process if they went down, and has anyone tested the backup plan?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] List every outside company with access to your systems or data.
- [ ] Mark the vendors supporting a critical process. These are your Tier 1 vendors.
- [ ] List the accounts and access paths each Tier 1 vendor holds.

**Days 31 to 60**

- [ ] Cut each vendor to the access the job requires.
- [ ] Require phishing-resistant sign-in for vendor accounts.
- [ ] Add contract terms: breach notice in hours, restoration commitments, and audit rights.
- [ ] Review the permissions every backup and management app holds. Remove dormant app connections.

**Days 61 to 90**

- [ ] Remove vendor access on the day work ends.
- [ ] Start the quarterly vendor access review.
- [ ] Write and test a backup plan for each vendor whose failure would stop a critical process.

## Done when

- Every Tier 1 vendor sits under continuous monitoring.
- Vendor access ends with the contract.
- Vendor single points of failure without a fallback trend to zero.
- Every backup and management app holds only the permissions the job requires, with no dormant connections.

## Common pitfalls

- Sharing one vendor account across a team.
- Leaving permanent remote tunnels open.
- Never removing access after a project ends.
- Treating a questionnaire as monitoring.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-02: Third-Party Risk Management, Concentration, and Contract Terms

**Objective.** Tier vendors, monitor critical ones continuously, plan for vendor failure, and fix contract terms.

**Scope.** Tiered vendor inventory. Continuous external monitoring and evidence review for Tier 1 vendors. Pre-contract due diligence. Single point of failure analysis with fallback or exit plans. Contract terms for breach notification SLA in hours, restoration, subcontractor disclosure, audit rights, and incident channel. Offboarding provisions.

**Key deliverables.**

- Tiered vendor register
- Continuous monitoring for Tier 1 vendors
- Due diligence standard
- Fallback and exit plans
- Contract security addendum
- Vendor offboarding checklist

**Success metrics.** Tier 1 vendors under continuous monitoring at 100 percent. Vendor single points of failure without a fallback trending to zero.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Vendor risk owner | Phase 1 | 2 to 7 | PRJ-07, PRJ-06 | 25K to 100K | $57,000 | $48,000 | $201,000 | 160 | Medium |

**Cost basis.** Vendor risk platform at $20,000 plus $130 per monitored vendor per year (100 vendors). Labor at 100 hours plus 3.2 per critical vendor, 8 hours of counsel for the contract addendum, and platform onboarding.

**Ways to lower cost.** Monitor only Tier 1 and Tier 2 vendors. Reuse the platform external scores for the attack surface project.

### PRJ-01: Identity Security: Phishing-Resistant MFA, Privileged Access, and Access Reviews (shared with another project)

**Objective.** Enforce phishing-resistant authentication everywhere and remove standing privileged access.

**Scope.** FIDO2 or certificate authentication for remote, admin, and all cloud and SaaS access. Legacy authentication disabled. Just-in-time privilege elevation and removal of standing local admin. Quarterly access reviews for users, service accounts, machine identities, vendors, and AI agents. API key and OAuth token rotation and expiry.

**Key deliverables.**

- Phishing-resistant MFA rollout
- Legacy auth disabled
- PAM with just-in-time elevation
- Quarterly access review cycle
- Vendor account governance
- Token and key rotation standard

**Success metrics.** Phishing-resistant enrollment at 100 percent of admins. Standing privileged accounts trending to zero.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Identity owner | Phase 1 | 2 to 10 | PRJ-06 | 100K to 500K | $121,800 | $21,700 | $186,900 | 260 | High |

**Cost basis.** Native Entra build on an existing Microsoft 365 E3 baseline. Entra ID P2 at $10 per user per month for 10 percent of users who hold privilege or vendor access. Hardware keys at $50 for admins and exception users. Labor at 260 hours plus 0.4 per employee.

**Ways to lower cost.** Use Entra native features and Windows Hello passkeys. Skip a third-party PAM vault until service accounts justify one.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Watch for attacks around the clock](06-watch-around-the-clock.md) | [All ten projects](README.md) | [Next: Rehearse your response before you need one](08-rehearse-your-response.md)
