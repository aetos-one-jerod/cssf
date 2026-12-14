---
title: "CSSF v2.1 area: Protect Your Data"
slug: data
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - data
last_reviewed: 2026-12-14
---


# Protect Your Data (DA)

> Keep backups attackers cannot reach, encrypt data, know where sensitive data lives, verify every payment instruction, and know the legal duties after a breach.

This area holds 5 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [DA1](#da1) | Backups of critical data, systems, identity services, and virtualization management | 10 | Tier 1 | S1 |
| [DA2](#da2) | Data at rest, data in motion, and cloud and SaaS data | 5 | Tier 3 | S5 |
| [DA3](#da3) | Sensitive data discovery, classification, and access scope | 8 | Tier 2 | S1, S4, S5, S6 |
| [DA4](#da4) | Wire transfers, payment instructions, and vendor bank detail changes | 6 | Tier 3 | S2 |
| [DA5](#da5) | Data protection compliance and breach notification readiness | 5 | Tier 3 | S5, S6 |

## DA1

**Backups of critical data, systems, identity services, and virtualization management**

**Business control question.** Do you keep backups of critical data and systems which an attacker cannot reach or alter, protected by separate logins, and test restoring from them?

**Technical control question.** Do you keep offline or immutable backups of critical data, systems, identity services, and virtualization management, protect the backup system itself with separate credentials, and test full restoration at scope?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 10 | Tier 1 | 100K to 500K | S1 | [Project 2](../../projects/02-recover-from-ransomware.md) (primary), [Project 6](../../projects/06-watch-around-the-clock.md) (supporting) |

**Business risk if absent.** Backups the attacker reaches, or which fail on restore, turn an incident into a shutdown. Modern ransomware targets backups, identity, and virtualization specifically to deny recovery. Drives operational, financial, legal, and cybersecurity risk.

**Evidence to demand from IT or a vendor.** Immutable or offline design, separate credential domain for backup infrastructure, last full scope restore test date and measured duration, backup of identity and virtualization management planes, restore success rate.

**Weight basis.** Mandiant 2026 documents ransomware deliberately targeting backups, identity, and virtualization to deny recovery. Veeam 2026 reports only 28 percent of organizations hit by operational loss or encryption incidents fully recovered their data. DBIR 2026 places ransomware in 48 percent of breaches.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.DS-11 Backups of data are created, protected, maintained, and tested | Primary |
| NIST CSF 2.0 | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | Supporting |
| NIST CSF 2.0 | RC.RP-04 Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms | Workbook only |
| ISO/IEC 27002:2022 | 8.13 Information backup | Primary |
| ISO/IEC 27002:2022 | 5.29 Information security during disruption | Supporting |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Supporting |
| ISO/IEC 27002:2022 | 8.14 Redundancy of information processing facilities | Supporting |
| CIS Controls v8.1 | 11.1 Establish and Maintain a Data Recovery Process | Primary |
| CIS Controls v8.1 | 11.2 Perform Automated Backups | Primary |
| CIS Controls v8.1 | 11.3 Protect Recovery Data | Primary |
| CIS Controls v8.1 | 11.4 Establish and Maintain an Isolated Instance of Recovery Data | Primary |
| CIS Controls v8.1 | 11.5 Test Data Recovery | Primary |

## DA2

**Data at rest, data in motion, and cloud and SaaS data**

**Business control question.** Is sensitive data encrypted, both stored and while the data moves, including data held in cloud and outside software?

**Technical control question.** Do you encrypt sensitive data at rest and in transit, including data held in cloud and SaaS platforms, with managed keys?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 5 | Tier 3 | 25K to 100K | S5 | [Project 10](../../projects/10-find-your-sensitive-data.md) (supporting) |

**Business risk if absent.** Unencrypted data turns a device loss into a reportable disclosure. Encryption reduces notification cost more than downtime. Drives cybersecurity and legal risk.

**Evidence to demand from IT or a vendor.** Encryption standard, disk and database encryption coverage against GV3 inventory, key management approach and rotation, cloud and SaaS encryption settings.

**Weight basis.** Weight set at Tier 3 because encryption addresses disclosure cost rather than operational disruption. Ransomware operators exfiltrate through authorized sessions, where data at rest encryption offers no protection. Sophos 2026 confirms exfiltration in 49.77 percent of ransomware cases.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | Primary |
| NIST CSF 2.0 | PR.DS-02 The confidentiality, integrity, and availability of data-in-transit are protected | Primary |
| ISO/IEC 27002:2022 | 8.24 Use of cryptography | Primary |
| ISO/IEC 27002:2022 | 5.14 Information transfer | Supporting |
| ISO/IEC 27002:2022 | 5.23 Information security for use of cloud services | Supporting |
| CIS Controls v8.1 | 3.6 Encrypt Data on End-User Devices | Primary |
| CIS Controls v8.1 | 3.10 Encrypt Sensitive Data in Transit | Primary |
| CIS Controls v8.1 | 3.11 Encrypt Sensitive Data at Rest | Primary |
| CIS Controls v8.1 | 3.9 Encrypt Data on Removable Media | Supporting |

## DA3

**Sensitive data discovery, classification, and access scope**

**Business control question.** Do you know exactly where sensitive data lives, how the data is labeled, and who has access, based on real scans rather than guesswork?

**Technical control question.** Do you know where your sensitive data lives, classify the data, and limit access on a least-privilege basis across on premises, cloud, and SaaS, with tooling output rather than judgement as the evidence?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | 100K to 500K | S1, S4, S5, S6 | [Project 10](../../projects/10-find-your-sensitive-data.md) (primary) |

**Business risk if absent.** Over broad access turns one compromised account into mass exfiltration, and the exposure is the single largest driver of extortion bargaining power. Drives cybersecurity, legal, and operational risk.

**Evidence to demand from IT or a vendor.** Data discovery tooling output, classification coverage, count of sensitive stores open to all employees, count of accounts able to export all data, stale permission review records, public link inventory.

**Weight basis.** Varonis 2025 reports 90 percent of organizations have exposed sensitive cloud data, 90 percent have sensitive files exposed to all employees through Copilot, 100 percent have at least one account able to export all data, and 66 percent have cloud data exposed to anonymous users.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.AM-07 Inventories of data and corresponding metadata for designated data types are maintained | Primary |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Supporting |
| NIST CSF 2.0 | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | Primary |
| ISO/IEC 27002:2022 | 5.12 Classification of information | Primary |
| ISO/IEC 27002:2022 | 5.15 Access control | Primary |
| ISO/IEC 27002:2022 | 8.3 Information access restriction | Primary |
| ISO/IEC 27002:2022 | 5.9 Inventory of information and other associated assets | Supporting |
| ISO/IEC 27002:2022 | 5.13 Labelling of information | Supporting |
| ISO/IEC 27002:2022 | 8.11 Data masking | Supporting |
| ISO/IEC 27002:2022 | 8.12 Data leakage prevention | Supporting |
| CIS Controls v8.1 | 3.2 Establish and Maintain a Data Inventory | Primary |
| CIS Controls v8.1 | 3.3 Configure Data Access Control Lists | Primary |
| CIS Controls v8.1 | 3.7 Establish and Maintain a Data Classification Scheme | Primary |
| CIS Controls v8.1 | 3.1 Establish and Maintain a Data Management Process | Supporting |
| CIS Controls v8.1 | 3.8 Document Data Flows | Supporting |
| CIS Controls v8.1 | 3.12 Segment Data Processing and Storage Based on Sensitivity | Supporting |
| CIS Controls v8.1 | 3.13 Deploy a Data Loss Prevention Solution | Supporting |
| CIS Controls v8.1 | 3.14 Log Sensitive Data Access | Supporting |
| CIS Controls v8.1 | 6.8 Define and Maintain Role-Based Access Control | Supporting |

## DA4

**Wire transfers, payment instructions, and vendor bank detail changes**

**Business control question.** Before your team changes a payment or wire instruction, do they confirm the request through a separately verified phone number, not one supplied in the request?

**Technical control question.** Do you require out-of-band verification and dual authorization for payment instructions, wire transfers, and vendor bank detail changes, using a phone number pulled from a source independent of the request itself, such as a maintained vendor directory, rather than a number supplied in the email, call, or voicemail asking for the change?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 6 | Tier 3 | Process only (under 25K) | S2 | [Project 5](../../projects/05-stop-payment-fraud.md) (primary) |

**Business risk if absent.** Business email compromise and funds transfer fraud are the most frequent cyber claims and are pure process failures. EDR and backups do not catch them. AI voice cloning now defeats a simple callback if the callback number itself came from the attacker. The loss is financial rather than operational. Drives financial and legal risk.

**Evidence to demand from IT or a vendor.** Out-of-band verification policy naming an independent number source, dual authorization thresholds, vendor bank change verification process, finance team training records, count of attempted fraud caught by the process.

**Weight basis.** Coalition 2026 puts business email compromise at 31 percent of claims with an average loss of 27,000 dollars, and funds transfer fraud at 27 percent of claims with an average loss of 141,000 dollars. High frequency, low disruption, which places the weight in Tier 3. Corrected in version 2: earlier versions described these as among the costliest claims. FBI IC3 2025 Annual Report: businesses reported over 30 million dollars in BEC losses with a confirmed AI nexus, primarily voice cloning used to request a wire payment, which is why the control now names the callback number source as the control point rather than the callback itself.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | Primary |
| NIST CSF 2.0 | GV.PO-01 Policy for managing cybersecurity risks is established based on organizational context, cybersecurity strategy, and priorities and is communicated and enforced | Workbook only |
| NIST CSF 2.0 | DE.CM-09 Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events | Workbook only |
| ISO/IEC 27002:2022 | 5.3 Segregation of duties | Primary |
| ISO/IEC 27002:2022 | 5.14 Information transfer | Supporting |
| ISO/IEC 27002:2022 | 6.3 Information security awareness, education and training | Supporting |
| ISO/IEC 27002:2022 | 6.8 Information security event reporting | Supporting |
| CIS Controls v8.1 | 9.5 Implement DMARC | Supporting |
| CIS Controls v8.1 | 14.2 Train Workforce Members to Recognize Social Engineering Attacks | Supporting |
| CIS Controls v8.1 | 14.6 Train Workforce Members on Recognizing and Reporting Security Incidents | Supporting |

Mapping notes: CIS Controls v8.1 has no payment verification safeguard. Mapping is supporting only.

## DA5

**Data protection compliance and breach notification readiness**

**Business control question.** Do you know your legal duties for protecting data and reporting a breach, and are you ready to notify the right people if one happens?

**Technical control question.** Do you map your data protection obligations across privacy law, contract, and sector rules, and maintain breach notification readiness including knowing what data would be reportable and to whom?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 5 | Tier 3 | 25K to 100K | S5, S6 | [Project 8](../../projects/08-rehearse-your-response.md) (supporting), [Project 10](../../projects/10-find-your-sensitive-data.md) (supporting) |

**Business risk if absent.** A breach is a legal and disclosure event as well as a technical one. Not knowing what is reportable lengthens notification and raises legal cost. Drives legal, financial, and market risk.

**Evidence to demand from IT or a vendor.** Obligation map by jurisdiction and contract, notification playbook with clock start definitions, record of reportable data classes by system, retained breach counsel, customer contract notification SLAs.

**Weight basis.** Weight set at Tier 3 as a cost-of-loss control rather than a frequency or duration control. Its effect appears in post incident legal and notification spend, which NetDiligence 2025 tracks within crisis services costs.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.OC-03 Legal, regulatory, and contractual requirements regarding cybersecurity, including privacy and civil liberties obligations, are understood and managed | Supporting |
| NIST CSF 2.0 | ID.IM-04 Incident response plans and other cybersecurity plans affecting operations are established, communicated, maintained, and improved | Primary |
| NIST CSF 2.0 | RS.CO-02 Internal and external stakeholders are notified of incidents | Primary |
| ISO/IEC 27002:2022 | 5.5 Contact with authorities | Primary |
| ISO/IEC 27002:2022 | 5.31 Legal, statutory, regulatory and contractual requirements | Primary |
| ISO/IEC 27002:2022 | 5.34 Privacy and protection of PII | Primary |
| ISO/IEC 27002:2022 | 5.24 Information security incident management planning and preparation | Supporting |
| ISO/IEC 27002:2022 | 5.26 Response to information security incidents | Supporting |
| ISO/IEC 27002:2022 | 5.33 Protection of records | Supporting |
| CIS Controls v8.1 | 17.2 Establish and Maintain Contact Information for Reporting Security Incidents | Primary |
| CIS Controls v8.1 | 3.1 Establish and Maintain a Data Management Process | Supporting |
| CIS Controls v8.1 | 3.2 Establish and Maintain a Data Inventory | Supporting |
| CIS Controls v8.1 | 3.4 Enforce Data Retention | Supporting |
| CIS Controls v8.1 | 17.4 Establish and Maintain an Incident Response Process | Supporting |

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
