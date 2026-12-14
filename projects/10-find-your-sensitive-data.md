---
title: "Project 10: Find your sensitive data and close extra access"
slug: 10-find-your-sensitive-data
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 10: Find your sensitive data and close extra access

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| DA3, ID3, PE3 | DA2, ID5, DA5, NW4 | S1, S4, S5, S6 | PRJ-15, PRJ-01 |

## What you do

Scan your systems and cloud services to find where customer, employee, and financial records live. Remove access nobody needs, starting with folders open to every employee and accounts able to export everything. Shut off a departing employee's or contractor's access on the last day, and match active accounts against the current staff list every quarter. Review the service accounts and app keys connecting your systems, and make every key short-lived and usable only from expected places. List the AI tools your people use, and control which company data each tool reaches.

## Why

Varonis found 88% of organizations still had enabled accounts belonging to former employees and contractors, with 15,000 per organization on average. Seven of 8 organizations had sensitive data open to every user. Broad access turns one stolen account into a mass data theft, and the size of the theft sets the attacker's leverage and your notification cost. In the CSSF v2.1 stress test, 10 of 55 observed AI-driven attack behaviors relied on service accounts and app keys, second only to application testing.

## What your IT team calls this

Data discovery and classification, access governance, joiner-mover-leaver process, non-human identity and secrets management, and AI usage controls.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [DA3](../learn/areas/data.md#da3) | Primary | Sensitive data discovery, classification, and access scope | 8 | Tier 2 |
| [ID3](../learn/areas/identities.md#id3) | Primary | User, service, and machine accounts, API keys, app secrets, and OAuth tokens | 9 | Tier 1 |
| [PE3](../learn/areas/people.md#pe3) | Primary | Hiring, onboarding, offboarding, and security policy foundation | 6 | Tier 3 |
| [DA2](../learn/areas/data.md#da2) | Supporting | Data at rest, data in motion, and cloud and SaaS data | 5 | Tier 3 |
| [ID5](../learn/areas/identities.md#id5) | Supporting | AI tools, agents, copilots, and model integrations, including unmanaged AI | 6 | Tier 3 |
| [DA5](../learn/areas/data.md#da5) | Supporting | Data protection compliance and breach notification readiness | 5 | Tier 3 |
| [NW4](../learn/areas/networks.md#nw4) | Supporting | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers | 8 | Tier 2 |

## Evidence to demand

- **DA3.** Data discovery tooling output, classification coverage, count of sensitive stores open to all employees, count of accounts able to export all data, stale permission review records, public link inventory.
- **ID3.** Access review cadence and records, shared account elimination, service and machine account inventory with owners, rotation, and expiry, percent of workloads on short-lived credentials, secret scanning coverage across repositories, images, and pipelines, network or location restrictions on service principals, alerts on app credential additions, OAuth grant review.
- **PE3.** Background check policy, remote identity verification procedure covering video interview integrity checks, onboarding and offboarding access checklists with completion records, time from departure to access removal, reconciliation of active accounts to active employees.

## Questions to ask your IT team or vendor

- Where do our customer, employee, and financial records live, based on a scan rather than memory?
- How many accounts hold rights to export everything, and who holds them?
- How many enabled accounts belong to people who left?
- How fast does access end after an employee or contractor leaves?
- How many service accounts and app keys exist, who owns each, and when does each expire?
- Which AI tools reach company data, and who approved them?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Run a data discovery scan across file shares, email, cloud storage, and core SaaS applications. Record where customer, employee, and financial records live.
- [ ] Count folders open to every employee, public sharing links, and accounts able to export all data.
- [ ] Match active accounts against the current staff and contractor list. Disable every account without a current owner.
- [ ] List the AI tools in use, approved or not.

**Days 31 to 60**

- [ ] Remove access nobody needs, starting with sensitive folders open to everyone and public links.
- [ ] Set a same-day offboarding rule for employees and contractors, with HR and IT sign-off.
- [ ] Inventory service accounts, app keys, and machine identities. Give each an owner and an expiry date.
- [ ] Decide which company data each approved AI tool reaches. Block unapproved tools.

**Days 61 to 90**

- [ ] Move high-value app keys to short-lived credentials usable only from expected networks. Alert when anyone adds a new app credential.
- [ ] Run the first quarterly access review, covering people, service accounts, vendors, and AI agents. Use the data and access review checklist.
- [ ] Label sensitive data and confirm encryption on every store holding the records.
- [ ] Record every exception with an owner and an end date.

## Done when

- A discovery scan maps every store of sensitive records, refreshed at least once a year.
- No enabled account lacks a current owner.
- Access ends on the last day for every departure.
- Every service account and app key has an owner and an expiry date, and high-value keys are short-lived.
- Every AI tool in use is approved, with a defined data scope.

## Common pitfalls

- Trusting an org chart in place of a discovery scan.
- Reviewing people and skipping service accounts and app keys.
- Disabling the directory account and leaving SaaS logins active.
- Blocking AI tools without offering an approved option.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-15: Data Discovery, Classification, Encryption, and Loss Prevention

**Objective.** Know where sensitive data lives, then restrict and encrypt sensitive data by classification.

**Scope.** Data discovery tooling across on-premises, cloud, and SaaS. Classification scheme. Least-privilege remediation of overexposed data. Encryption at rest and in transit with managed keys. Data loss prevention for data in use.

**Key deliverables.**

- Data inventory with classification
- Overexposure remediation report
- Encryption standard with key management
- DLP policies

**Success metrics.** Sensitive files exposed to all employees trending to zero. Encryption coverage of sensitive stores at 100 percent.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Data owner with security operations lead | Phase 3 | 8 to 16 | PRJ-07, PRJ-06 | 25K to 100K | $90,000 | $53,800 | $251,400 | 200 | Medium |

**Cost basis.** Labor at 140 hours plus 0.44 per employee. Purview Suite at $12 per user per month for 40 percent of users who handle sensitive data. Cloud-native scanning at $10,000 and key management at $5,000 per year.

**Ways to lower cost.** License Purview for sensitive-data users only. Use cloud-native scanners before a standalone data security platform.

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

[Previous: Test every app and portal you put online](09-test-every-app-and-portal.md) | [All ten projects](README.md)
