---
title: "Project 6: Watch for attacks around the clock"
slug: 06-watch-around-the-clock
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 6: Watch for attacks around the clock

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| UP1, DV1, NW4 | ID4, DA1, PE2 | S1, S2, S4, S5, S6 | PRJ-05, PRJ-14 |

## What you do

Install protection software on every laptop, server, and phone used for work, set to stop threats, not only report them. Compare the count of protected devices against the master list from Project 4, including VPN gateways and older servers. Have a person or provider watch alerts 24 hours a day, with pre-approved authority to disconnect a compromised machine. Automate containment for high-confidence alerts so a compromised machine or account gets cut off in minutes. Plant decoy accounts and keys wired to the responder. Keep security records for at least 90 days so investigators see what happened, and stop servers from sending data to places they have no reason to reach.

## Why

Sophos found 88% of ransomware launched outside business hours. Cases with around-the-clock monitoring found attackers in a median of 2 days, against 5 days for firms calling for help after the fact. Many firewalls keep records for only seven days by default. In 2026, AI-driven intrusions reached privileged cloud access in under three hours, and ReliaQuest measured a 6.3-hour mean time to contain without automation against as little as 3 minutes with automation.

## What your IT team calls this

Endpoint detection and response (EDR) in blocking mode, managed detection and response, automated response playbooks, deception, log retention, and egress filtering. The 90-day figure is a planning assumption, not a sourced standard.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [UP1](../learn/areas/uptime.md#up1) | Primary | Around the clock detection, triage, and containment authority | 10 | Tier 1 |
| [DV1](../learn/areas/devices.md#dv1) | Primary | Laptops, workstations, servers, mobile, remote, and BYOD devices | 9 | Tier 1 |
| [NW4](../learn/areas/networks.md#nw4) | Primary | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers | 8 | Tier 2 |
| [ID4](../learn/areas/identities.md#id4) | Supporting | Identity provider, directory, and authentication logs | 7 | Tier 2 |
| [DA1](../learn/areas/data.md#da1) | Supporting | Backups of critical data, systems, identity services, and virtualization management | 10 | Tier 1 |
| [PE2](../learn/areas/people.md#pe2) | Supporting | Executives, legal, communications, IT, finance, and key vendors | 8 | Tier 2 |

## Evidence to demand

- **UP1.** Hours of monitoring coverage, named provider or internal rota with contractual response time, pre-delegated containment authority in writing, automated containment playbooks and the detections they act on, decoy accounts and honeytokens deployed, mean time to detect and mean time to contain in minutes over the last four incidents, quarterly out of hours escalation test result against the target.
- **DV1.** EDR coverage as agents deployed divided by GV3 inventory count, by device class, including contractor and BYOD devices, plus agent health and tamper protection status. EDR count reconciled against network discovery, including VPN gateways, appliances, container hosts, and older Linux servers.
- **NW4.** Central log platform, source coverage against GV3 inventory, retention period per source in days, firewall and edge retention setting, two sample investigations end to end. Outbound allow-list for production servers covering webhook, tunneling, file transfer, and unapproved AI services, and alert rules for bursts of cloud control-plane and permission-testing calls. Log storage tamper-protected and separate from the administrator accounts it records.

## Questions to ask your IT team or vendor

- Who answers an alert at 2 a.m. on a Sunday, and does the responder hold authority to isolate a host alone?
- What percent of the inventory runs protection in blocking mode?
- How long do firewall and identity logs stay available?
- Which log sources are missing?
- Which alerts isolate a machine or account automatically, and how many minutes does containment take?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Compare protected devices with the master list from Project 4, including VPN gateways, appliances, container hosts, and older servers. List devices without protection.
- [ ] Set the protection software to block threats, not only report.
- [ ] Write the pre-approved authority to disconnect a compromised machine.
- [ ] Choose how nights and weekends get covered: provider, staff rotation, or both.

**Days 31 to 60**

- [ ] Send logs from identity, firewall, servers, and cloud to one place.
- [ ] Set retention to at least 90 days. Treat 90 days as a planning assumption.
- [ ] Route alerts to the around-the-clock responder.
- [ ] Run the first unannounced out-of-hours call test.
- [ ] Block production servers from webhook, tunneling, and file-sharing services they have no reason to reach.

**Days 61 to 90**

- [ ] Measure coverage, time to detect, and time to contain.
- [ ] Tune alerts with the responder.
- [ ] Schedule the call test every quarter.
- [ ] Automate isolation for the highest-confidence alerts and measure time to contain in minutes.
- [ ] Plant decoy accounts and keys, and route any use straight to the responder.

## Done when

- Protection covers 100 percent of the master list.
- The responder meets the contracted time on every call test.
- Mean time to contain stays under 4 hours overall, and automated containment acts in minutes on high-confidence alerts.

## Common pitfalls

- Running protection in detect-only mode.
- Sending alerts to a shared inbox.
- Keeping the firewall default of seven days of logs.
- Rolling out to part of the fleet and calling the job done.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-05: 24x7 Managed Detection and Response with Full EDR and Email Threat Protection (shared with another project)

**Objective.** Detect and contain attacks around the clock with EDR on every device and a contracted response time.

**Scope.** EDR on every workstation, laptop, server, and mobile device including BYOD used for work. 24x7 MDR with named responder and pre-delegated isolation authority. Contractual response SLA. Threat intelligence feed. Email authentication with SPF, DKIM, and DMARC at enforcement plus link and attachment sandboxing across email and collaboration tools.

**Key deliverables.**

- EDR at full coverage
- MDR contract with response SLA
- Pre-delegated isolation authority
- Incident declaration criteria
- DMARC at p=reject
- Email and collaboration sandboxing

**Success metrics.** EDR coverage at 100 percent. Mean time to detect under 24 hours. Mean time to contain under 4 hours. Quarterly out-of-hours escalation test inside SLA.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Security operations lead | Phase 1 | 1 to 4 | None | 25K to 100K | $37,000 | $118,800 | $393,400 | 120 | High |

**Cost basis.** Managed detection with bundled EDR at $14 per endpoint per month for 600 endpoints ($16 under 400, $11.50 over 800). Email protection at $3 per user per month. Onboarding at 40 hours plus 0.08 per endpoint, plus DMARC enforcement.

**Ways to lower cost.** Pick an MDR provider with a bundled agent, 90-day log retention, and a tabletop. Bundle email protection with the Microsoft license where available.

### PRJ-14: Centralized Security Logging, Retention, and Identity Telemetry

**Objective.** Collect and retain security and identity logs long enough to investigate and prove a claim.

**Scope.** Central log platform for network, edge, server, cloud, SaaS, and identity sources. Retention set by investigation and insurance needs. Edge and firewall retention defaults raised. Alerts on anomalous sign-in and privilege change. Evidence integrity for incident data.

**Key deliverables.**

- Log source coverage map
- Central log platform
- Retention standard
- Identity anomaly alerts
- Evidence integrity procedure

**Success metrics.** Percent of critical log sources onboarded at 100. Retention meets standard on every edge device.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Security operations lead | Phase 2 | 5 to 10 | PRJ-05 | 25K to 100K | $77,500 | $55,000 | $242,500 | 160 | Medium |

**Cost basis.** Cloud SIEM at $80 per employee per year with free Microsoft sources and tiered retention. Onboarding at 120 hours plus 0.38 per employee. Run adds detection tuning.

**Ways to lower cost.** Ingest only security-relevant sources and use the low-cost tier for retention. Ask the MDR provider to supply log retention to cut licensing.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Stop payment fraud and executive impersonation](05-stop-payment-fraud.md) | [All ten projects](README.md) | [Next: Control what your vendors reach](07-control-what-vendors-reach.md)
