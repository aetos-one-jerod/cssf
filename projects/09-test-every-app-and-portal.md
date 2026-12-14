---
title: "Project 9: Test every app and portal you put online"
slug: 09-test-every-app-and-portal
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 9: Test every app and portal you put online

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| NW5 | ID1, DV5, ID3, NW4 | S1, S2, S3, S4, S5, S6 | PRJ-03 |

## What you do

List every website, portal, and API where customers, partners, brokers, or employees sign in or pull records, including test systems left online. Test each one for flaws letting one user read another person's records. Give those logins MFA, lockout after failed attempts, and protection against automated guessing. Limit how fast and how many records any one session pulls, and alert on unusual volume. Keep app keys and passwords out of code and out of web pages. Watch your build and release process and your checkout pages for unauthorized changes. If outside developers or software vendors run these apps, write these tests into their contracts.

## Why

In October 2026, AI agents took personal data on about 67,000 people from South Korean financial firms through loan-broker, employee, and sales-support portals, while core banking systems held. Detection took 15 to 68 hours at three banks. One attack on Shinhan Bank entered through a loan-broker login and exposed 25,729 people's records. In the CSSF v2.1 stress test, 15 of 55 observed AI-driven attack behaviors relied on application testing, more than on any other control.

## What your IT team calls this

Application security testing with authenticated authorization testing (IDOR and authentication bypass), customer identity protection, API rate limiting, secret scanning, and build pipeline integrity.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [NW5](../learn/areas/networks.md#nw5) | Primary | Internet facing and business critical applications, SaaS, APIs, and partner, customer, and employee portals | 9 | Tier 1 |
| [ID1](../learn/areas/identities.md#id1) | Supporting | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins | 9 | Tier 1 |
| [DV5](../learn/areas/devices.md#dv5) | Supporting | Change, release, third-party agent and firmware updates, and your own build pipelines and customer-facing pages | 6 | Tier 3 |
| [ID3](../learn/areas/identities.md#id3) | Supporting | User, service, and machine accounts, API keys, app secrets, and OAuth tokens | 9 | Tier 1 |
| [NW4](../learn/areas/networks.md#nw4) | Supporting | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers | 8 | Tier 2 |

## Evidence to demand

- **NW5.** Inventory of every internet-facing application and API reconciled to GV3, including partner, broker, employee mobile, sales-support, and pre-production systems, authenticated authorization testing results within 12 months covering IDOR, authentication bypass, and missing API authentication, rate limits and records-per-session alerts on login, search, and record endpoints, response field minimization, generic error messages to unauthenticated users, secret scan of shipped JavaScript, application scan reports, authenticated testing coverage, remediation SLAs by severity, secure development standard.

## Questions to ask your IT team or vendor

- Which websites, portals, and APIs hold customer, partner, or employee records, and who owns each?
- Which public applications had an authorization test in the last 12 months?
- How many records does one session pull before anyone gets an alert?
- Which customer, partner, and broker logins lack MFA, lockout, or bot defense?
- Where do app keys and passwords live, and would we know if one leaked into a web page or a public code site?
- Who approves a change to our build and release pipeline, and would we see tampering?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] List every website, portal, and API where customers, partners, brokers, or employees sign in or pull records. Include mobile app back ends and test systems left online. Use the application register.
- [ ] Name an owner for each application, inside the business or at the vendor.
- [ ] Turn on MFA, lockout after failed attempts, and bot defense for every customer, partner, and broker login.
- [ ] Scan code repositories, container images, and shipped web pages for exposed keys and passwords.

**Days 31 to 60**

- [ ] Test each application for authorization flaws: one user reading another user's records, logins bypassed, APIs answering with no login.
- [ ] Put rate limits and records-per-session alerts on login, search, export, and record pages.
- [ ] Trim API responses to the fields each screen needs.
- [ ] Take test systems off the internet or put them behind the company sign-in.

**Days 61 to 90**

- [ ] Fix or shield every authorization flaw found, then retest.
- [ ] Protect build and release pipelines with strong sign-in and approval for changes.
- [ ] Monitor scripts on checkout and payment pages for unauthorized changes.
- [ ] Write authorization testing and rate limits into contracts with outside developers and software vendors.

## Done when

- Every public application and API has an owner and passed an authorization test inside 12 months.
- Every customer, partner, and broker login has MFA, lockout, and bot defense.
- Rate limits and records-per-session alerts run on every page and API serving records.
- No app key or password sits in code, images, or shipped web pages.

## Common pitfalls

- Treating a clean vulnerability scan as proof an application checks who sees what.
- Protecting employee logins and forgetting the portals built for partners and customers.
- Leaving test and staging systems online with real data.
- Assuming the vendor hosting a portal tests the portal.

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

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Rehearse your response before you need one](08-rehearse-your-response.md) | [All ten projects](README.md) | [Next: Find your sensitive data and close extra access](10-find-your-sensitive-data.md)
