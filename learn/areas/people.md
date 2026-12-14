---
title: "CSSF v2.1 area: Protect Your People"
slug: people
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - people
last_reviewed: 2026-12-14
---


# Protect Your People (PE)

> Train people to spot impersonation, exercise the response plan, control access from hire to exit, and secure remote work.

This area holds 4 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [PE1](#pe1) | All staff, contractors, on-site partners, and help desk and support functions | 8 | Tier 2 | S1, S2 |
| [PE2](#pe2) | Executives, legal, communications, IT, finance, and key vendors | 8 | Tier 2 | None |
| [PE3](#pe3) | Hiring, onboarding, offboarding, and security policy foundation | 6 | Tier 3 | S5 |
| [PE4](#pe4) | Remote, hybrid, traveling workers, and off premises company devices | 5 | Tier 3 | None |

## PE1

**All staff, contractors, on-site partners, and help desk and support functions**

**Business control question.** Are your people trained to spot scams, including fake executive phone or video calls, and does your help desk verify identity before resetting a password?

**Technical control question.** Do you train your people to identify and report threats across email, voice, and messaging, including AI-generated voice and video impersonation of executives or familiar contacts, run realistic phishing and vishing simulations, and equip help desk staff with identity verification procedures for password and MFA reset requests?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | 25K to 100K | S1, S2 | [Project 1](../../projects/01-lock-down-every-login.md) (supporting), [Project 5](../../projects/05-stop-payment-fraud.md) (primary) |

**Business risk if absent.** Voice phishing and help desk impersonation now bypass email controls entirely, and a help desk MFA reset defeats your strongest authentication control. AI voice and video cloning has moved this from a theoretical risk to a reported loss category. Drives cybersecurity and operational risk.

**Evidence to demand from IT or a vendor.** Training completion rates, phishing and vishing simulation click and report rates over time, help desk identity verification procedure and its exception rate, synthetic media awareness module completion for finance and executive-adjacent staff, reporting rate as the primary metric rather than click rate.

**Weight basis.** Mandiant 2026 ranks voice phishing the second most common initial infection vector at 11 percent, while email phishing fell to 6 percent. DBIR 2026 places the human element in 62 percent of breaches and pretexting at 6 percent of initial access. KnowBe4 2026 reports 85.8 percent of phishing attacks were AI driven over six months. FBI IC3 2025 Annual Report: over 22,000 complaints reported an AI nexus with adjusted losses exceeding 893 million dollars, including voice cloning used in BEC, distress or grandparent scams, and investment fraud, and identifies finance and executive-adjacent staff as the consistent target population.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | Primary |
| NIST CSF 2.0 | PR.AT-02 Individuals in specialized roles are provided with awareness and training so they possess the knowledge and skills to perform relevant tasks with cybersecurity risks in mind | Primary |
| NIST CSF 2.0 | PR.AA-03 Users, services, and hardware are authenticated | Workbook only |
| ISO/IEC 27002:2022 | 6.3 Information security awareness, education and training | Primary |
| ISO/IEC 27002:2022 | 6.8 Information security event reporting | Primary |
| CIS Controls v8.1 | 14.1 Establish and Maintain a Security Awareness Program | Primary |
| CIS Controls v8.1 | 14.2 Train Workforce Members to Recognize Social Engineering Attacks | Primary |
| CIS Controls v8.1 | 14.6 Train Workforce Members on Recognizing and Reporting Security Incidents | Primary |
| CIS Controls v8.1 | 14.9 Conduct Role-Specific Security Awareness and Skills Training | Primary |
| CIS Controls v8.1 | 14.3 Train Workforce Members on Authentication Best Practices | Supporting |
| CIS Controls v8.1 | 14.4 Train Workforce on Data Handling Best Practices | Supporting |
| CIS Controls v8.1 | 14.5 Train Workforce Members on Causes of Unintentional Data Exposure | Supporting |
| CIS Controls v8.1 | 14.7 Train Workforce on How to Identify and Report if Their Enterprise Assets are Missing Security Updates | Supporting |
| CIS Controls v8.1 | 14.8 Train Workforce on the Dangers of Connecting to and Transmitting Enterprise Data Over Insecure Networks | Supporting |
| CIS Controls v8.1 | 17.3 Establish and Maintain an Enterprise Process for Reporting Incidents | Supporting |

## PE2

**Executives, legal, communications, IT, finance, and key vendors**

**Business control question.** Have you run a real incident drill with leadership and key vendors, covering ransomware, wire fraud, and a vendor outage, and fixed what the drill exposed?

**Technical control question.** Do you exercise your incident response plan with all stakeholders, with scenarios covering ransomware with data theft, funds transfer fraud, and a critical vendor outage, and do you carry the findings into remediation?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | 25K to 100K | None | [Project 0](../../projects/00-name-an-executive-owner.md) (supporting), [Project 6](../../projects/06-watch-around-the-clock.md) (supporting), [Project 8](../../projects/08-rehearse-your-response.md) (primary) |

**Business risk if absent.** An untested plan fails under pressure, and the failure shows up as hours of additional downtime. Drives operational, legal, financial, and market risk.

**Evidence to demand from IT or a vendor.** Tested plan, last tabletop date and participant list including executives and legal, scenario coverage against the Loss Scenarios tab, after action items with owners and closure dates.

**Weight basis.** Set at Tier 2. Marsh McLennan Cyber Risk Intelligence Center, August 27, 2025, ranked incident response planning fourth among twelve tracked controls in reducing breach claim likelihood, behind EDR, logging and monitoring, and awareness and phishing testing, and noted planning also drives secondary gains in security behavior and control implementation. No percentage reduction was published for this control, an earlier workbook's 13 percent figure does not appear in the source and has been removed rather than corrected. Weight reflects the ordinal ranking, not an unverified statistic.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | RS.MA-01 The incident response plan is executed in coordination with relevant third parties once an incident is declared | Primary |
| NIST CSF 2.0 | ID.IM-02 Improvements are identified from security tests and exercises, including those done in coordination with suppliers and relevant third parties | Primary |
| NIST CSF 2.0 | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | Primary |
| ISO/IEC 27002:2022 | 5.24 Information security incident management planning and preparation | Primary |
| ISO/IEC 27002:2022 | 5.26 Response to information security incidents | Supporting |
| ISO/IEC 27002:2022 | 5.27 Learning from information security incidents | Supporting |
| ISO/IEC 27002:2022 | 5.29 Information security during disruption | Supporting |
| ISO/IEC 27002:2022 | 5.30 ICT readiness for business continuity | Supporting |
| CIS Controls v8.1 | 17.4 Establish and Maintain an Incident Response Process | Primary |
| CIS Controls v8.1 | 17.7 Conduct Routine Incident Response Exercises | Primary |
| CIS Controls v8.1 | 17.5 Assign Key Roles and Responsibilities | Supporting |
| CIS Controls v8.1 | 17.6 Define Mechanisms for Communicating During Incident Response | Supporting |
| CIS Controls v8.1 | 17.8 Conduct Post-Incident Reviews | Supporting |
| CIS Controls v8.1 | 17.9 Establish and Maintain Security Incident Thresholds | Supporting |

## PE3

**Hiring, onboarding, offboarding, and security policy foundation**

**Business control question.** Do you verify the identity of new hires and contractors, including remote interviews where someone might fake a voice or video, and control access from day one to their last day?

**Technical control question.** Do you screen new hires and contractors appropriately, verify identity at hire including for remote and video-interviewed roles where a candidate might use voice or video spoofing to obtain network access, and govern access at onboarding and offboarding with completion records?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 6 | Tier 3 | Process only (under 25K) | S5 | [Project 10](../../projects/10-find-your-sensitive-data.md) (primary) |

**Business risk if absent.** Weak hiring and offboarding leaves orphaned access and, increasingly, fraudulent employees inside the perimeter. Remote video interviewing has created a distinct new path where a spoofed candidate's goal is network access rather than a paycheck. Drives legal, operational, and cybersecurity risk.

**Evidence to demand from IT or a vendor.** Background check policy, remote identity verification procedure covering video interview integrity checks, onboarding and offboarding access checklists with completion records, time from departure to access removal, reconciliation of active accounts to active employees.

**Weight basis.** Mandiant 2026 attributes part of the rise in global median dwell time to 14 days to DPRK IT worker operations. Varonis 2025 reports 88 percent of organizations carry stale but enabled ghost user accounts. FBI IC3 2025 Annual Report documents voice and video spoofing during remote job interviews, noting audio and lip movement misalignment as an observable indicator, with the goal typically network access rather than direct financial loss.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Supporting |
| NIST CSF 2.0 | GV.RR-04 Cybersecurity is included in human resources practices | Primary |
| NIST CSF 2.0 | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Workbook only |
| ISO/IEC 27002:2022 | 5.11 Return of assets | Primary |
| ISO/IEC 27002:2022 | 6.1 Screening | Primary |
| ISO/IEC 27002:2022 | 6.5 Responsibilities after termination or change of employment | Primary |
| ISO/IEC 27002:2022 | 5.18 Access rights | Supporting |
| ISO/IEC 27002:2022 | 6.2 Terms and conditions of employment | Supporting |
| ISO/IEC 27002:2022 | 6.4 Disciplinary process | Supporting |
| ISO/IEC 27002:2022 | 6.6 Confidentiality or non-disclosure agreements | Supporting |
| CIS Controls v8.1 | 6.1 Establish an Access Granting Process | Primary |
| CIS Controls v8.1 | 6.2 Establish an Access Revoking Process | Primary |
| CIS Controls v8.1 | 5.1 Establish and Maintain an Inventory of Accounts | Supporting |
| CIS Controls v8.1 | 5.3 Disable Dormant Accounts | Supporting |
| CIS Controls v8.1 | 14.1 Establish and Maintain a Security Awareness Program | Supporting |

## PE4

**Remote, hybrid, traveling workers, and off premises company devices**

**Business control question.** Are laptops and devices used outside the office protected with encryption, screen privacy, and a safe way to dispose of old equipment?

**Technical control question.** Do you secure remote and home work environments and company devices off premises, covering managed enrollment, full disk encryption, screen privacy, and secure disposal of media?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 5 | Tier 3 | 25K to 100K | None | None |

**Business risk if absent.** The workplace is everywhere. Unmanaged home setups extend the attack surface into uncontrolled space. Drives operational, cybersecurity, and legal risk.

**Evidence to demand from IT or a vendor.** Remote work policy, managed enrollment percentage, full disk encryption coverage on remote devices, secure disposal process and certificates.

**Weight basis.** Set at Tier 3 because the underlying protection is delivered by ID1, DV1, and DA2 measured at full coverage. This control exists to stop remote and BYOD populations being excluded from those denominators.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.PS-01 Configuration management practices are established and applied | Primary |
| NIST CSF 2.0 | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | Supporting |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Supporting |
| ISO/IEC 27002:2022 | 6.7 Remote working | Primary |
| ISO/IEC 27002:2022 | 7.9 Security of assets off-premises | Primary |
| ISO/IEC 27002:2022 | 8.1 User endpoint devices | Primary |
| ISO/IEC 27002:2022 | 7.7 Clear desk and clear screen | Supporting |
| CIS Controls v8.1 | 3.6 Encrypt Data on End-User Devices | Primary |
| CIS Controls v8.1 | 4.11 Enforce Remote Wipe Capability on Portable End-User Devices | Primary |
| CIS Controls v8.1 | 4.1 Establish and Maintain a Secure Configuration Process | Supporting |
| CIS Controls v8.1 | 4.3 Configure Automatic Session Locking on Enterprise Assets | Supporting |
| CIS Controls v8.1 | 4.5 Implement and Manage a Firewall on End-User Devices | Supporting |
| CIS Controls v8.1 | 4.10 Enforce Automatic Device Lockout on Portable End-User Devices | Supporting |
| CIS Controls v8.1 | 4.12 Separate Enterprise Workspaces on Mobile End-User Devices | Supporting |
| CIS Controls v8.1 | 12.7 Ensure Remote Devices Use a VPN and are Connecting to an Enterprise's AAA Infrastructure | Supporting |
| CIS Controls v8.1 | 14.8 Train Workforce on the Dangers of Connecting to and Transmitting Enterprise Data Over Insecure Networks | Supporting |

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
