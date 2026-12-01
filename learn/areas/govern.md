---
title: "CSSF v2.0 area: Govern Your Risk"
slug: govern
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - govern
last_reviewed: 2026-12-01
---


# Govern Your Risk (GV)

> Own the risk, rank the business, and know what you have. These four controls set the owner, the priorities, the inventory every coverage number divides by, and the insurance terms.

This area holds 4 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [GV1](#gv1) | Executive accountability, decision rights, and reporting cadence for cyber risk | 6 | Tier 3 | None |
| [GV2](#gv2) | Risk appetite, business impact tiering, and downtime tolerance | 8 | Tier 2 | S5 |
| [GV3](#gv3) | Single authoritative inventory of hardware, software, cloud, SaaS, data stores, and identities | 9 | Tier 1 | None |
| [GV4](#gv4) | Cyber insurance, sublimits, waiting periods, contingent business interruption, and retainers | 7 | Tier 2 | S2, S3 |

## GV1

**Executive accountability, decision rights, and reporting cadence for cyber risk**

**Business control question.** Does one named leader own cyber risk, with the authority to shut down systems during an attack and a set schedule for reporting to the board?

**Technical control question.** Is a named executive accountable for cyber risk, with defined decision rights (including authority to halt operations or isolate systems during an incident) and a set reporting cadence to the board or sponsor?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 6 | Tier 3 | Process only (under 25K) | None | [Project 0](../../projects/00-name-an-executive-owner.md) (primary) |

**Business risk if absent.** Unowned risk is unmanaged risk. Without pre-delegated authority, containment waits for a phone call at 2am. Drives operational and legal risk.

**Evidence to demand from IT or a vendor.** Named owner and role, written decision rights and escalation thresholds, last four board or sponsor reporting packs, delegation of containment authority.

**Weight basis.** WEF Global Cybersecurity Outlook 2026 records divergent CEO and CISO risk priorities, with CEOs ranking cyber enabled fraud first and CISOs ranking ransomware and supply chain first. Divergence at the top is a governance failure, not a technical one.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.RR-01 Organizational leadership is responsible and accountable for cybersecurity risk and fosters a culture which is risk-aware, ethical, and continually improving | Primary |
| NIST CSF 2.0 | GV.RR-02 Roles, responsibilities, and authorities related to cybersecurity risk management are established, communicated, understood, and enforced | Primary |
| NIST CSF 2.0 | GV.OC-02 Internal and external stakeholders are understood, and their needs and expectations regarding cybersecurity risk management are understood and considered | Primary |
| ISO/IEC 27002:2022 | 5.2 Information security roles and responsibilities | Primary |
| ISO/IEC 27002:2022 | 5.4 Management responsibilities | Primary |
| ISO/IEC 27002:2022 | 5.1 Policies for information security | Supporting |
| CIS Controls v8.1 | 17.1 Designate Personnel to Manage Incident Handling | Supporting |
| CIS Controls v8.1 | 17.5 Assign Key Roles and Responsibilities | Supporting |

Mapping notes: CIS Controls v8.1 has no safeguard for executive accountability or board reporting. Mapping is supporting only.

## GV2

**Risk appetite, business impact tiering, and downtime tolerance**

**Business control question.** Have you decided how much downtime and cost each part of the business is able to absorb, so security spending follows what matters most?

**Technical control question.** Have you documented your risk appetite and tiered your business processes by downtime tolerance and revenue or cost at risk per day, so security spend follows business impact?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | 25K to 100K | S5 | [Project 0](../../projects/00-name-an-executive-owner.md) (supporting), [Project 2](../../projects/02-recover-from-ransomware.md) (supporting) |

**Business risk if absent.** Controls applied evenly across an uneven business protect the wrong things. Loss concentrates in a few processes. Drives operational, financial, and strategic risk.

**Evidence to demand from IT or a vendor.** Written risk appetite statement, business impact analysis output, per process downtime tolerance and cost per day, sign off by process owners.

**Weight basis.** NetDiligence 2025 shows loss concentration: 4 percent of SME claims exceeded 1 million dollars, and large companies at 2 percent of claims drove 51 percent of total incident cost. Enterprise wide averages hide the tail.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.RM-01 Risk management objectives are established and agreed to by organizational stakeholders | Primary |
| NIST CSF 2.0 | GV.RM-04 Strategic direction describing appropriate risk response options is established and communicated | Primary |
| NIST CSF 2.0 | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Primary |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Primary |
| ISO/IEC 27002:2022 | 5.29 Information security during disruption | Supporting |
| ISO/IEC 27002:2022 | 5.1 Policies for information security | Supporting |
| CIS Controls v8.1 | 3.7 Establish and Maintain a Data Classification Scheme | Supporting |
| CIS Controls v8.1 | 11.1 Establish and Maintain a Data Recovery Process | Supporting |

Mapping notes: CIS Controls v8.1 has no business impact analysis safeguard. Mapping is supporting only.

## GV3

**Single authoritative inventory of hardware, software, cloud, SaaS, data stores, and identities**

**Business control question.** Do you keep one master list of every device, app, cloud service, and account the business uses, with an owner and importance ranking for each?

**Technical control question.** Do you maintain one authoritative inventory of hardware, software, cloud workloads, SaaS applications, data stores, and identities, each with a named owner and a business criticality tier?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 100K to 500K | None | [Project 4](../../projects/04-know-what-the-internet-sees.md) (supporting) |

**Business risk if absent.** Every other control scores against a denominator. Without an inventory, coverage percentages are guesses. Drives cybersecurity and operational risk.

**Evidence to demand from IT or a vendor.** Inventory source of record, reconciliation between discovery tooling and the register, percent of records with a named owner, refresh frequency, count of unmanaged assets found in the last scan.

**Weight basis.** DBIR 2026 puts exploitation of vulnerabilities at 31 percent of initial access, up 55 percent year over year. VulnCheck 2026 attributes 42.5 percent of 2025 exploited vulnerabilities to end of life or likely end of life edge devices. Both failures start as inventory failures.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.AM-01 Inventories of hardware managed by the organization are maintained | Primary |
| NIST CSF 2.0 | ID.AM-02 Inventories of software, services, and systems managed by the organization are maintained | Primary |
| NIST CSF 2.0 | ID.AM-03 Representations of the organization's authorized network communication and internal and external network data flows are maintained | Primary |
| NIST CSF 2.0 | ID.AM-04 Inventories of services provided by suppliers are maintained | Primary |
| ISO/IEC 27002:2022 | 5.9 Inventory of information and other associated assets | Primary |
| ISO/IEC 27002:2022 | 8.9 Configuration management | Supporting |
| CIS Controls v8.1 | 1.1 Establish and Maintain Detailed Enterprise Asset Inventory | Primary |
| CIS Controls v8.1 | 2.1 Establish and Maintain a Software Inventory | Primary |
| CIS Controls v8.1 | 3.2 Establish and Maintain a Data Inventory | Primary |
| CIS Controls v8.1 | 5.1 Establish and Maintain an Inventory of Accounts | Primary |
| CIS Controls v8.1 | 1.2 Address Unauthorized Assets | Supporting |
| CIS Controls v8.1 | 1.3 Use an Active Discovery Tool | Supporting |
| CIS Controls v8.1 | 2.4 Use Automated Software Inventory Tools | Supporting |
| CIS Controls v8.1 | 5.5 Establish and Maintain an Inventory of Service Accounts | Supporting |
| CIS Controls v8.1 | 6.6 Establish and Maintain an Inventory of Authentication and Authorization Systems | Supporting |
| CIS Controls v8.1 | 15.1 Establish and Maintain an Inventory of Service Providers | Supporting |

## GV4

**Cyber insurance, sublimits, waiting periods, contingent business interruption, and retainers**

**Business control question.** Is your cyber insurance sized to match a real loss, with a waiting period shorter than your recovery time, and reviewed every year?

**Technical control question.** Do you hold cyber coverage sized against a modelled loss, with the business interruption waiting period shorter than your demonstrated recovery time, and with contingent business interruption, social engineering, and retainer provisions reviewed annually?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | 25K to 100K | S2, S3 | [Project 5](../../projects/05-stop-payment-fraud.md) (supporting), [Project 8](../../projects/08-rehearse-your-response.md) (supporting) |

**Business risk if absent.** Policy terms set the net cost of a disruption more directly than most technical controls. A waiting period longer than your outage means the policy pays nothing. Drives financial and operational risk.

**Evidence to demand from IT or a vendor.** Policy schedule with limits and sublimits, waiting period in hours against tested RTO, contingent and dependent business interruption wording, social engineering sublimit, named panel counsel and forensics retainer, ransom payment policy.

**Weight basis.** NetDiligence 2025 reports insurer payouts covered 69 percent of total incident cost for organizations under 2 billion dollars in revenue and 27 percent for large companies. Coalition 2026 puts average loss at 116,000 dollars globally and 262,000 dollars for ransomware.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.RM-06 A standardized method for calculating, documenting, categorizing, and prioritizing cybersecurity risks is established and communicated | Primary |
| NIST CSF 2.0 | GV.SC-01 A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established and agreed to by organizational stakeholders | Workbook only |
| ISO/IEC 27002:2022 | 5.24 Information security incident management planning and preparation | Supporting |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Supporting |
| ISO/IEC 27002:2022 | 5.31 Legal, statutory, regulatory and contractual requirements | Supporting |
| CIS Controls v8.1 | 17.4 Establish and Maintain an Incident Response Process | Supporting |

Mapping notes: ISO/IEC 27002 has no cyber insurance control. Mapping is supporting only. CIS Controls v8.1 has no cyber insurance safeguard. Mapping is supporting only.

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
