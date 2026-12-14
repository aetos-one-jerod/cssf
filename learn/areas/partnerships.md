---
title: "CSSF v2.1 area: Protect Your Partnerships"
slug: partnerships
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - partnerships
last_reviewed: 2026-12-14
---


# Protect Your Partnerships (PA)

> Vendors hold your data and your uptime. These five controls tier vendors, govern their access, cover on-site access, find single points of failure, and fix contract terms.

This area holds 5 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [PA1](#pa1) | Vendors, SaaS platforms, managed providers, and development partners | 9 | Tier 1 | S3 |
| [PA2](#pa2) | Vendor access to your systems, data, and accounts, including backup and management apps | 8 | Tier 2 | S3 |
| [PA3](#pa3) | On-site vendors, contractors, building systems, and OT | 4 | Tier 3 | None |
| [PA4](#pa4) | Vendor concentration and single points of failure | 8 | Tier 2 | S3 |
| [PA5](#pa5) | Contractual notification, restoration, and audit terms | 7 | Tier 2 | S3 |

## PA1

**Vendors, SaaS platforms, managed providers, and development partners**

**Business control question.** Do you rank vendors by risk and monitor their security on an ongoing basis, instead of relying on a one-time questionnaire?

**Technical control question.** Do you maintain a tiered vendor inventory and verify the security posture of critical vendors through continuous external monitoring and evidence, rather than through a questionnaire and an attestation alone?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 25K to 100K | S3 | [Project 7](../../projects/07-control-what-vendors-reach.md) (primary) |

**Business risk if absent.** Unmanaged vendor risk transfers their failures to your balance sheet and your customers, and the category grows fastest in the data. Drives operational, legal, market, and cybersecurity risk.

**Evidence to demand from IT or a vendor.** Tiered vendor inventory reconciled to spend and to system access, percent of tier 1 vendors under continuous monitoring, SOC 2 or equivalent with scope and exceptions read rather than filed, evidence of vendor patching timelines.

**Weight basis.** DBIR 2026 reports third-party involvement in 48 percent of breaches, up 60 percent year over year after doubling the year before, and finds only 23 percent of third-party organizations fully remediated missing or improperly secured cloud MFA. SecurityScorecard 2026 reports 78 percent of organizations cover under 50 percent of their vendor ecosystem while 90 percent remain confident of seamless continuity.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.SC-01 A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established and agreed to by organizational stakeholders | Primary |
| NIST CSF 2.0 | GV.SC-04 Suppliers are known and prioritized by criticality | Primary |
| NIST CSF 2.0 | GV.SC-07 The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship | Primary |
| ISO/IEC 27002:2022 | 5.19 Information security in supplier relationships | Primary |
| ISO/IEC 27002:2022 | 5.21 Managing information security in the ICT supply chain | Primary |
| ISO/IEC 27002:2022 | 5.22 Monitoring, review and change management of supplier services | Primary |
| ISO/IEC 27002:2022 | 5.20 Addressing information security within supplier agreements | Supporting |
| ISO/IEC 27002:2022 | 5.23 Information security for use of cloud services | Supporting |
| CIS Controls v8.1 | 15.1 Establish and Maintain an Inventory of Service Providers | Primary |
| CIS Controls v8.1 | 15.2 Establish and Maintain a Service Provider Management Policy | Primary |
| CIS Controls v8.1 | 15.3 Classify Service Providers | Primary |
| CIS Controls v8.1 | 15.5 Assess Service Providers | Primary |
| CIS Controls v8.1 | 15.6 Monitor Service Providers | Primary |
| CIS Controls v8.1 | 15.4 Ensure Service Provider Contracts Include Security Requirements | Supporting |
| CIS Controls v8.1 | 15.7 Securely Decommission Service Providers | Supporting |

## PA2

**Vendor access to your systems, data, and accounts, including backup and management apps**

**Business control question.** Do vendors and the apps they run get only the access they need to your systems, with strong login security, and is the access removed the moment the engagement ends?

**Technical control question.** Do you govern and least-privilege the access vendors and providers hold to your systems, data, and cloud accounts, require phishing-resistant authentication on those accounts, remove access promptly when an engagement ends, and treat backup, remote management, and other SaaS apps holding tenant-wide permissions as privileged identities, removing dormant consents?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | 25K to 100K | S3 | [Project 1](../../projects/01-lock-down-every-login.md) (supporting), [Project 7](../../projects/07-control-what-vendors-reach.md) (primary) |

**Business risk if absent.** Vendor accounts and integrations are a standing path in, and lingering access after an engagement ends is a breach waiting for a schedule. Drives operational, cybersecurity, and legal risk.

**Evidence to demand from IT or a vendor.** Vendor access inventory, least privilege scoping per vendor, authentication method on vendor accounts, access expiry dates, offboarding records with dates, OAuth and SaaS-to-SaaS integration review. Consent scopes for every backup and management app, dormant consent removal records, and sign-in alerts for vendor apps from unexpected networks.

**Weight basis.** CrowdStrike 2026 attributes 35 percent of cloud incidents to valid account abuse. Varonis 2025 reports 52 percent of employees use high risk OAuth applications, the same integration path vendors use. Added in v2.1: the ConnectWise Cloud Backup compromise used the backup app's own pre-granted Microsoft 365 access, and ConnectWise told partners to check tenants with old or dormant connections (eSecurity Planet, October 19, 2026).

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.SC-04 Suppliers are known and prioritized by criticality | Supporting |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
| NIST CSF 2.0 | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Primary |
| ISO/IEC 27002:2022 | 5.15 Access control | Primary |
| ISO/IEC 27002:2022 | 5.18 Access rights | Primary |
| ISO/IEC 27002:2022 | 5.19 Information security in supplier relationships | Supporting |
| ISO/IEC 27002:2022 | 5.20 Addressing information security within supplier agreements | Supporting |
| ISO/IEC 27002:2022 | 8.2 Privileged access rights | Supporting |
| ISO/IEC 27002:2022 | 8.5 Secure authentication | Supporting |
| CIS Controls v8.1 | 6.1 Establish an Access Granting Process | Primary |
| CIS Controls v8.1 | 6.2 Establish an Access Revoking Process | Primary |
| CIS Controls v8.1 | 6.8 Define and Maintain Role-Based Access Control | Primary |
| CIS Controls v8.1 | 5.3 Disable Dormant Accounts | Supporting |
| CIS Controls v8.1 | 6.3 Require MFA for Externally-Exposed Applications | Supporting |
| CIS Controls v8.1 | 6.4 Require MFA for Remote Network Access | Supporting |
| CIS Controls v8.1 | 15.6 Monitor Service Providers | Supporting |

## PA3

**On-site vendors, contractors, building systems, and OT**

**Business control question.** Do you control who is allowed to enter your buildings and operational areas, including visitors, vendors, and contractors?

**Technical control question.** Do you govern physical and on-site access for visitors, vendors, and contractors, including building and operational technology systems, and protect any physical sites you operate?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 4 | Tier 3 | Process only (under 25K) | None | None |

**Business risk if absent.** On-site vendors and building systems are an overlooked path to core and safety systems. Drives operational and cybersecurity risk, with safety stakes where critical infrastructure is present.

**Evidence to demand from IT or a vendor.** Visitor and vendor sign in, escort policy, locked server and network rooms, segregated OT and building system access, contractor offboarding.

**Weight basis.** Set at Tier 3 for the general population. Where operational technology is present, the Sector Overlay tab replaces this control with a scored OT control set at Tier 1 and Tier 2 weights.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AA-06 Physical access to assets is managed, monitored, and enforced commensurate with risk | Primary |
| NIST CSF 2.0 | ID.AM-01 Inventories of hardware managed by the organization are maintained | Supporting |
| ISO/IEC 27002:2022 | 7.1 Physical security perimeters | Primary |
| ISO/IEC 27002:2022 | 7.2 Physical entry | Primary |
| ISO/IEC 27002:2022 | 7.3 Securing offices, rooms and facilities | Primary |
| ISO/IEC 27002:2022 | 5.19 Information security in supplier relationships | Supporting |
| ISO/IEC 27002:2022 | 7.4 Physical security monitoring | Supporting |
| ISO/IEC 27002:2022 | 7.6 Working in secure areas | Supporting |
| CIS Controls v8.1 | 13.9 Deploy Port-Level Access Control | Supporting |

Mapping notes: CIS Controls v8.1 gives limited coverage of physical security. Mapping is supporting only.

## PA4

**Vendor concentration and single points of failure**

**Business control question.** Have you identified every vendor whose failure would stop a critical process, and do you have a backup plan for each one?

**Technical control question.** Have you identified every vendor or platform which supports a critical process with no tested alternative, and do you hold a documented fallback or exit plan for each?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | Process only (under 25K) | S3 | [Project 7](../../projects/07-control-what-vendors-reach.md) (supporting) |

**Business risk if absent.** Concentration converts one vendor's incident into your outage, and no security control you own will shorten the outage. This is the disruption exposure most often missing from a vendor program. Drives operational, financial, and market risk.

**Evidence to demand from IT or a vendor.** Critical process to vendor map from the Critical Processes tab, list of single points of failure with no alternative, documented fallback or exit plan per item, last exit or failover test date, contractual data portability terms.

**Weight basis.** New in version 2. DBIR 2026 places third-party involvement at 48 percent of breaches. SecurityScorecard 2026 reports 90 percent of leaders believe operations would continue seamlessly through a critical vendor incident while 78 percent cover under half their ecosystem, which is a confidence gap rather than a capability.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.SC-02 Cybersecurity roles and responsibilities for suppliers, customers, and partners are established, communicated, and coordinated internally and externally | Primary |
| NIST CSF 2.0 | GV.SC-08 Relevant suppliers and other third parties are included in incident planning, response, and recovery activities | Primary |
| NIST CSF 2.0 | ID.AM-04 Inventories of services provided by suppliers are maintained | Supporting |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Primary |
| ISO/IEC 27002:2022 | 8.14 Redundancy of information processing facilities | Primary |
| ISO/IEC 27002:2022 | 5.21 Managing information security in the ICT supply chain | Supporting |
| ISO/IEC 27002:2022 | 5.22 Monitoring, review and change management of supplier services | Supporting |
| ISO/IEC 27002:2022 | 5.29 Information security during disruption | Supporting |
| CIS Controls v8.1 | 15.3 Classify Service Providers | Supporting |
| CIS Controls v8.1 | 15.5 Assess Service Providers | Supporting |
| CIS Controls v8.1 | 15.7 Securely Decommission Service Providers | Supporting |

Mapping notes: CIS Controls v8.1 has no vendor concentration safeguard. Mapping is supporting only.

## PA5

**Contractual notification, restoration, and audit terms**

**Business control question.** Do your key vendor contracts require them to report a breach within hours, commit to restoring service, and let you audit their security?

**Technical control question.** Do your critical vendor contracts carry a breach notification SLA measured in hours, restoration commitments, subcontractor disclosure, audit rights, and a defined communication channel for use during an incident?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | Process only (under 25K) | S3 | [Project 7](../../projects/07-control-what-vendors-reach.md) (supporting) |

**Business risk if absent.** Without contractual terms you learn about your vendor's incident from the news and wait in line for restoration behind their larger customers. Drives operational, legal, and market risk.

**Evidence to demand from IT or a vendor.** Contract clause inventory across tier 1 vendors, notification SLA in hours, restoration and service credit terms, subcontractor disclosure obligation, named incident contact and out of band channel, audit rights exercised at least once.

**Weight basis.** New in version 2. SecurityScorecard 2026 reports 55 percent of organizations still coordinate with vendors during a breach by phone, meeting, or email, and 60 percent take eight days or more to remediate a high severity issue.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.SC-05 Requirements to address cybersecurity risks in supply chains are established, prioritized, and integrated into contracts and other types of agreements with suppliers and other relevant third parties | Primary |
| NIST CSF 2.0 | GV.SC-06 Planning and due diligence are performed to reduce risks before entering into formal supplier or other third-party relationships | Primary |
| NIST CSF 2.0 | GV.SC-08 Relevant suppliers and other third parties are included in incident planning, response, and recovery activities | Primary |
| ISO/IEC 27002:2022 | 5.20 Addressing information security within supplier agreements | Primary |
| ISO/IEC 27002:2022 | 5.19 Information security in supplier relationships | Supporting |
| ISO/IEC 27002:2022 | 5.21 Managing information security in the ICT supply chain | Supporting |
| ISO/IEC 27002:2022 | 5.22 Monitoring, review and change management of supplier services | Supporting |
| CIS Controls v8.1 | 15.4 Ensure Service Provider Contracts Include Security Requirements | Primary |
| CIS Controls v8.1 | 15.2 Establish and Maintain a Service Provider Management Policy | Supporting |
| CIS Controls v8.1 | 15.5 Assess Service Providers | Supporting |
| CIS Controls v8.1 | 15.7 Securely Decommission Service Providers | Supporting |

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
