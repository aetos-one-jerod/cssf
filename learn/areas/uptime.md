---
title: "CSSF v2.1 area: Protect Your Uptime"
slug: uptime
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - uptime
last_reviewed: 2026-12-14
---


# Protect Your Uptime (UP)

> New in version 2. Business disruption is the target. These five controls cover around-the-clock response, recovery proven by test, manual workarounds, dependency maps, and crisis capability.

This area holds 5 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [UP1](#up1) | Around the clock detection, triage, and containment authority | 10 | Tier 1 | S1, S4, S5, S6 |
| [UP2](#up2) | Recovery time and recovery point objectives, proven by test | 9 | Tier 1 | S1 |
| [UP3](#up3) | Manual workarounds and degraded-mode operating procedures | 7 | Tier 2 | S3 |
| [UP4](#up4) | Process to system to vendor dependency mapping | 7 | Tier 2 | S3 |
| [UP5](#up5) | Crisis management, external response capability, and disclosure execution | 7 | Tier 2 | S1, S2 |

## UP1

**Around the clock detection, triage, and containment authority**

**Business control question.** Do you have someone watching for attacks around the clock, with pre-approved authority and automated tools to shut compromised systems down in minutes, and a guaranteed response time?

**Technical control question.** Do you have detection and response coverage outside business hours, with a named responder, pre-delegated authority to isolate systems without waiting for executive approval, automated containment for high-confidence detections, decoy accounts or honeytokens wired to the responder, and a contractual response time measured in minutes?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 10 | Tier 1 | 100K to 500K | S1, S4, S5, S6 | [Project 6](../../projects/06-watch-around-the-clock.md) (primary) |

**Business risk if absent.** Attackers work when you do not. Every hour between compromise and containment is an hour of dwell, exfiltration, and eventual downtime. This is the highest impact control on disruption duration. Drives operational, financial, and cybersecurity risk.

**Evidence to demand from IT or a vendor.** Hours of monitoring coverage, named provider or internal rota with contractual response time, pre-delegated containment authority in writing, automated containment playbooks and the detections they act on, decoy accounts and honeytokens deployed, mean time to detect and mean time to contain in minutes over the last four incidents, quarterly out of hours escalation test result against the target.

**Weight basis.** Sophos 2026 reports 88.10 percent of ransomware was deployed during non-business hours and 78.85 percent of exfiltration occurred off hours, and records median dwell of 2 days for managed detection cases against 5 days for reactive incident response cases. Mandiant 2026 documents access handoffs between actors in under 30 seconds. Added in v2.1: ARTEX-driven intrusions reached privileged cloud access in under three hours (Microsoft, November 25, 2026), and in one Mandiant case deep access came 15 minutes after the first compromised account. ReliaQuest Annual Threat Report 2025 records a 6.3 hour mean time to contain without automated response against as little as 3 minutes with automated response.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Primary |
| NIST CSF 2.0 | DE.AE-06 Information on adverse events is provided to authorized staff and tools | Primary |
| NIST CSF 2.0 | RS.MA-02 Incident reports are triaged and validated | Primary |
| NIST CSF 2.0 | RS.MI-01 Incidents are contained | Primary |
| ISO/IEC 27002:2022 | 5.25 Assessment and decision on information security events | Primary |
| ISO/IEC 27002:2022 | 5.26 Response to information security incidents | Primary |
| ISO/IEC 27002:2022 | 8.16 Monitoring activities | Primary |
| ISO/IEC 27002:2022 | 5.24 Information security incident management planning and preparation | Supporting |
| ISO/IEC 27002:2022 | 6.8 Information security event reporting | Supporting |
| ISO/IEC 27002:2022 | 8.15 Logging | Supporting |
| CIS Controls v8.1 | 13.1 Centralize Security Event Alerting | Primary |
| CIS Controls v8.1 | 17.1 Designate Personnel to Manage Incident Handling | Primary |
| CIS Controls v8.1 | 17.5 Assign Key Roles and Responsibilities | Primary |
| CIS Controls v8.1 | 8.11 Conduct Audit Log Reviews | Supporting |
| CIS Controls v8.1 | 10.7 Use Behavior-Based Anti-Malware Software | Supporting |
| CIS Controls v8.1 | 13.2 Deploy a Host-Based Intrusion Detection Solution | Supporting |
| CIS Controls v8.1 | 13.11 Tune Security Event Alerting Thresholds | Supporting |
| CIS Controls v8.1 | 17.3 Establish and Maintain an Enterprise Process for Reporting Incidents | Supporting |

## UP2

**Recovery time and recovery point objectives, proven by test**

**Business control question.** Have you set a target for how fast you need to recover and how much data loss you accept, and proven you meet the target with a real test?

**Technical control question.** Have you defined recovery time and recovery point objectives for each critical process and proven them by full-scope restoration test within the last 12 months, with the measured result recorded rather than the target?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 25K to 100K | S1 | [Project 2](../../projects/02-recover-from-ransomware.md) (primary) |

**Business risk if absent.** Confidence in recovery is not recovery capability, and the gap only appears during the incident. An unmeasured RTO is a guess your insurance waiting period is priced against. Drives operational and financial risk.

**Evidence to demand from IT or a vendor.** RTO and RPO per critical process, last full scope test date, measured restore duration against target, scope of what was restored, gap register with owners.

**Weight basis.** Veeam 2026 reports 90 percent of security leaders were highly to extremely confident of recovering inside their defined RTOs, while only 28 percent of organizations suffering operational loss or encryption fully recovered their data, 29 percent ended with data loss, downtime, or business disruption, and 38 percent experienced extended downtime of critical systems.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | Supporting |
| NIST CSF 2.0 | RC.RP-02 Recovery actions are selected, scoped, prioritized, and performed | Primary |
| NIST CSF 2.0 | RC.RP-04 Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms | Workbook only |
| NIST CSF 2.0 | RC.RP-05 The integrity of restored assets is verified, systems and services are restored, and normal operating status is confirmed | Primary |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Primary |
| ISO/IEC 27002:2022 | 8.13 Information backup | Primary |
| ISO/IEC 27002:2022 | 5.29 Information security during disruption | Supporting |
| ISO/IEC 27002:2022 | 8.14 Redundancy of information processing facilities | Supporting |
| CIS Controls v8.1 | 11.1 Establish and Maintain a Data Recovery Process | Primary |
| CIS Controls v8.1 | 11.5 Test Data Recovery | Primary |
| CIS Controls v8.1 | 11.2 Perform Automated Backups | Supporting |
| CIS Controls v8.1 | 11.4 Establish and Maintain an Isolated Instance of Recovery Data | Supporting |

## UP3

**Manual workarounds and degraded-mode operating procedures**

**Business control question.** Do your most critical business processes keep running without computers for a while, and have staff practiced the workaround?

**Technical control question.** Do your top critical processes have documented manual or degraded-mode operating procedures which keep the business running without IT, and have staff exercised the procedures in the last 12 months?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | Process only (under 25K) | S3 | [Project 2](../../projects/02-recover-from-ransomware.md) (supporting), [Project 8](../../projects/08-rehearse-your-response.md) (supporting) |

**Business risk if absent.** Revenue stops when the process stops, not when the server stops. A workable manual path converts a shutdown into a slowdown. Drives operational, financial, and market risk.

**Evidence to demand from IT or a vendor.** Documented workaround per critical process, last exercise date and participants, maximum duration the workaround sustains, dependencies the workaround still requires, customer communication plan for degraded mode.

**Weight basis.** New in version 2. Veeam 2026 reports 38 percent of organizations experienced extended downtime of critical systems, which is the exposure this control addresses directly and no earlier control addressed at all.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | RC.RP-03 The integrity of backups and other restoration assets is verified before using them for restoration | Workbook only |
| NIST CSF 2.0 | ID.IM-01 Improvements are identified from evaluations | Workbook only |
| ISO/IEC 27002:2022 | 5.29 Information security during disruption | Primary |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Primary |

Mapping notes: CIS Controls v8.1 does not address manual or degraded-mode operations. No mapping.

## UP4

**Process to system to vendor dependency mapping**

**Business control question.** Do you know which systems, data, and vendors each critical business process depends on, and do you update the map every year?

**Technical control question.** Do you maintain a dependency map from each critical process to the systems, data, identities, and vendors the process requires, and refresh the map at least annually?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | 25K to 100K | S3 | [Project 2](../../projects/02-recover-from-ransomware.md) (supporting) |

**Business risk if absent.** Without a dependency map, recovery sequencing is improvised during the worst hours of the year, and restoration order determines total downtime. Drives operational and financial risk.

**Evidence to demand from IT or a vendor.** Dependency map per critical process, recovery sequencing order derived from the map, identity and authentication dependencies identified, vendor dependencies reconciled to PA4, last refresh date.

**Weight basis.** New in version 2. Mandiant 2026 documents ransomware targeting identity and virtualization management, which are dependencies rather than assets and are routinely missing from recovery plans.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.AM-04 Inventories of services provided by suppliers are maintained | Supporting |
| NIST CSF 2.0 | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Primary |
| NIST CSF 2.0 | RC.RP-03 The integrity of backups and other restoration assets is verified before using them for restoration | Workbook only |
| ISO/IEC 27002:2022 | 5.9 Inventory of information and other associated assets | Primary |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Primary |
| ISO/IEC 27002:2022 | 5.19 Information security in supplier relationships | Supporting |
| ISO/IEC 27002:2022 | 5.21 Managing information security in the ICT supply chain | Supporting |
| CIS Controls v8.1 | 1.1 Establish and Maintain Detailed Enterprise Asset Inventory | Supporting |
| CIS Controls v8.1 | 2.1 Establish and Maintain a Software Inventory | Supporting |
| CIS Controls v8.1 | 3.8 Document Data Flows | Supporting |
| CIS Controls v8.1 | 12.4 Establish and Maintain Architecture Diagram(s) | Supporting |
| CIS Controls v8.1 | 15.1 Establish and Maintain an Inventory of Service Providers | Supporting |
| CIS Controls v8.1 | 15.3 Classify Service Providers | Supporting |

Mapping notes: CIS Controls v8.1 has no process dependency mapping safeguard. Mapping is supporting only.

## UP5

**Crisis management, external response capability, and disclosure execution**

**Business control question.** Do you have response help lined up in advance, including forensics, legal, and communications support, and have you already decided your stance on paying a ransom?

**Technical control question.** Do you hold pre-arranged incident response, forensics, breach counsel, and communications capability with defined activation authority, plus a decided position on ransom payment before you need one?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | 25K to 100K | S1, S2 | [Project 5](../../projects/05-stop-payment-fraud.md) (supporting), [Project 8](../../projects/08-rehearse-your-response.md) (primary) |

**Business risk if absent.** Negotiating retainers during an incident costs days and bargaining power. An undecided ransom position turns a technical decision into a board argument mid-outage. Drives operational, legal, financial, and market risk.

**Evidence to demand from IT or a vendor.** Signed retainers or panel arrangements with response times, named activation authority and threshold, ransom payment position approved in advance, holding statements drafted, out of band communication method tested, insurer notification requirements understood.

**Weight basis.** New in version 2, splitting execution capability from PE2 exercise. Coalition 2026 shows active claims management stabilizing loss trends, with global severity down 19 percent year over year to an average of 116,000 dollars.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | RS.MA-01 The incident response plan is executed in coordination with relevant third parties once an incident is declared | Primary |
| NIST CSF 2.0 | RS.CO-02 Internal and external stakeholders are notified of incidents | Primary |
| NIST CSF 2.0 | RS.CO-03 Information is shared with designated internal and external stakeholders | Primary |
| NIST CSF 2.0 | RC.CO-03 Recovery activities and progress in restoring operational capabilities are communicated to designated internal and external stakeholders | Primary |
| ISO/IEC 27002:2022 | 5.24 Information security incident management planning and preparation | Primary |
| ISO/IEC 27002:2022 | 5.26 Response to information security incidents | Primary |
| ISO/IEC 27002:2022 | 5.5 Contact with authorities | Supporting |
| ISO/IEC 27002:2022 | 5.6 Contact with special interest groups | Supporting |
| ISO/IEC 27002:2022 | 5.28 Collection of evidence | Supporting |
| CIS Controls v8.1 | 17.4 Establish and Maintain an Incident Response Process | Primary |
| CIS Controls v8.1 | 17.5 Assign Key Roles and Responsibilities | Primary |
| CIS Controls v8.1 | 17.6 Define Mechanisms for Communicating During Incident Response | Primary |
| CIS Controls v8.1 | 17.2 Establish and Maintain Contact Information for Reporting Security Incidents | Supporting |
| CIS Controls v8.1 | 17.8 Conduct Post-Incident Reviews | Supporting |

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
