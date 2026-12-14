---
title: "CSSF loss scenarios"
slug: loss-scenarios
category: learn
tags:
  - cssf
  - loss-scenarios
  - risk
last_reviewed: 2026-12-14
---


# Loss scenarios: weakest-link scoring

A chain is only as closed as its worst control. The CSSF scores each scenario at its minimum, never at its average or its sum. These six scores are the operational read on your exposure.

![Five CSSF loss scenarios and their chains](../assets/loss-scenarios.png)

Read the weakest scenario first, then the critical asset gap, then reported readiness. A composite above 80 percent with a scenario score below 40 percent means you have one open path and a comfortable average.

## S1. Ransomware with data theft and denied recovery

The severity event. Coalition 2026 average loss 262,000 dollars, DBIR 2026 ransomware present in 48 percent of breaches.

| Chain stage | Control | Weight | Tier | What the control covers |
| --- | --- | --- | --- | --- |
| Entry: exposed edge | NW1 | 9 | Tier 1 | Internet facing systems, edge devices, and remote management interfaces |
| Entry: unpatched exploit | DV2 | 9 | Tier 1 | Operating systems, applications, and server and cloud workloads |
| Entry: credential and session theft | ID1 | 9 | Tier 1 | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins |
| Entry: vishing and help desk reset | PE1 | 8 | Tier 2 | All staff, contractors, on-site partners, and help desk and support functions |
| Escalation: standing privilege | ID2 | 9 | Tier 1 | Standing privileges, local admin rights, and privileged accounts across endpoints and cloud |
| Spread: flat network | NW3 | 7 | Tier 2 | Wired, wireless, cloud, remote, guest, vendor, and OT traffic |
| Detection: off hours containment | UP1 | 10 | Tier 1 | Around the clock detection, triage, and containment authority |
| Investigation: log retention | NW4 | 8 | Tier 2 | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers |
| Impact: exfiltration scope | DA3 | 8 | Tier 2 | Sensitive data discovery, classification, and access scope |
| Recovery: immutable tested backups | DA1 | 10 | Tier 1 | Backups of critical data, systems, identity services, and virtualization management |
| Recovery: proven RTO | UP2 | 9 | Tier 1 | Recovery time and recovery point objectives, proven by test |
| Recovery: crisis execution | UP5 | 7 | Tier 2 | Crisis management, external response capability, and disclosure execution |

## S2. Business email compromise and funds transfer fraud

The frequency event. Coalition 2026: 31 percent and 27 percent of claims, average loss 27,000 and 141,000 dollars.

| Chain stage | Control | Weight | Tier | What the control covers |
| --- | --- | --- | --- | --- |
| Entry: email authentication and filtering | NW2 | 6 | Tier 3 | Email gateway, business email, and message filtering |
| Entry: session and token theft | ID1 | 9 | Tier 1 | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins |
| Entry: staff and help desk | PE1 | 8 | Tier 2 | All staff, contractors, on-site partners, and help desk and support functions |
| Detection: anomalous sign in | ID4 | 7 | Tier 2 | Identity provider, directory, and authentication logs |
| Interruption: out of band payment verification | DA4 | 6 | Tier 3 | Wire transfers, payment instructions, and vendor bank detail changes |
| Transfer: social engineering sublimit | GV4 | 7 | Tier 2 | Cyber insurance, sublimits, waiting periods, contingent business interruption, and retainers |
| Recovery: recall and notification speed | UP5 | 7 | Tier 2 | Crisis management, external response capability, and disclosure execution |

## S3. Critical vendor or SaaS outage

The concentration event. DBIR 2026: third-party involvement in 48 percent of breaches, up 60 percent year over year.

| Chain stage | Control | Weight | Tier | What the control covers |
| --- | --- | --- | --- | --- |
| Exposure: vendor posture | PA1 | 9 | Tier 1 | Vendors, SaaS platforms, managed providers, and development partners |
| Exposure: vendor access | PA2 | 8 | Tier 2 | Vendor access to your systems, data, and accounts, including backup and management apps |
| Exposure: single point of failure | PA4 | 8 | Tier 2 | Vendor concentration and single points of failure |
| Response: contractual terms | PA5 | 7 | Tier 2 | Contractual notification, restoration, and audit terms |
| Trigger: unstaged vendor change | DV5 | 6 | Tier 3 | Change, release, third-party agent and firmware updates, and your own build pipelines and customer-facing pages |
| Response: dependency map | UP4 | 7 | Tier 2 | Process to system to vendor dependency mapping |
| Continuity: manual workaround | UP3 | 7 | Tier 2 | Manual workarounds and degraded-mode operating procedures |
| Transfer: contingent business interruption | GV4 | 7 | Tier 2 | Cyber insurance, sublimits, waiting periods, contingent business interruption, and retainers |

## S4. Cloud and SaaS tenancy compromise

The identity event. CrowdStrike 2026: 82 percent of detections malware free, 35 percent of cloud incidents involved valid accounts.

| Chain stage | Control | Weight | Tier | What the control covers |
| --- | --- | --- | --- | --- |
| Entry: phishing-resistant authentication | ID1 | 9 | Tier 1 | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins |
| Entry: tokens and service accounts | ID3 | 9 | Tier 1 | User, service, and machine accounts, API keys, app secrets, and OAuth tokens |
| Escalation: privileged roles | ID2 | 9 | Tier 1 | Standing privileges, local admin rights, and privileged accounts across endpoints and cloud |
| Exposure: configuration and drift | DV3 | 7 | Tier 2 | Server, workload, cloud, and identity system configuration |
| Exposure: agent permissions | ID5 | 6 | Tier 3 | AI tools, agents, copilots, and model integrations, including unmanaged AI |
| Detection: identity telemetry | ID4 | 7 | Tier 2 | Identity provider, directory, and authentication logs |
| Containment: off hours response | UP1 | 10 | Tier 1 | Around the clock detection, triage, and containment authority |
| Impact: data exposure scope | DA3 | 8 | Tier 2 | Sensitive data discovery, classification, and access scope |

## S5. Insider, offboarding, and mass data exfiltration

The quiet event. Varonis 2025: 88 percent hold enabled ghost users, 100 percent have an account able to export all data.

| Chain stage | Control | Weight | Tier | What the control covers |
| --- | --- | --- | --- | --- |
| Entry: screening and offboarding | PE3 | 6 | Tier 3 | Hiring, onboarding, offboarding, and security policy foundation |
| Exposure: access review | ID3 | 9 | Tier 1 | User, service, and machine accounts, API keys, app secrets, and OAuth tokens |
| Exposure: data discovery and scope | DA3 | 8 | Tier 2 | Sensitive data discovery, classification, and access scope |
| Impact: encryption and key control | DA2 | 5 | Tier 3 | Data at rest, data in motion, and cloud and SaaS data |
| Detection: log coverage | NW4 | 8 | Tier 2 | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers |
| Detection: response coverage | UP1 | 10 | Tier 1 | Around the clock detection, triage, and containment authority |
| Impact: knowing what matters | GV2 | 8 | Tier 2 | Risk appetite, business impact tiering, and downtime tolerance |
| Cost: notification readiness | DA5 | 5 | Tier 3 | Data protection compliance and breach notification readiness |

## S6. Outside data theft through applications

The agentic event. Zscaler 2026: personal data of about 67,000 people taken from Korean financial firms through peripheral web portals and APIs.

| Chain stage | Control | Weight | Tier | What the control covers |
| --- | --- | --- | --- | --- |
| Exposure: unknown applications | GV3 | 9 | Tier 1 | Single authoritative inventory of hardware, software, cloud, SaaS, data stores, and identities |
| Exposure: internet footprint | NW1 | 9 | Tier 1 | Internet facing systems, edge devices, and remote management interfaces |
| Entry: application and API flaws | NW5 | 9 | Tier 1 | Internet facing and business critical applications, SaaS, APIs, and partner, customer, and employee portals |
| Entry: customer and partner logins | ID1 | 9 | Tier 1 | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins |
| Entry: exposed secrets | ID3 | 9 | Tier 1 | User, service, and machine accounts, API keys, app secrets, and OAuth tokens |
| Impact: records within reach | DA3 | 8 | Tier 2 | Sensitive data discovery, classification, and access scope |
| Detection: logs and outbound traffic | NW4 | 8 | Tier 2 | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers |
| Containment: minutes, not hours | UP1 | 10 | Tier 1 | Around the clock detection, triage, and containment authority |
| Cost: notification readiness | DA5 | 5 | Tier 3 | Data protection compliance and breach notification readiness |

[Back to the learning index](00-start-here.md)
