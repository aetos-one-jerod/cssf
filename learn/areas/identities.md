---
title: "CSSF v2.1 area: Protect Your Identities"
slug: identities
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - identities
last_reviewed: 2026-12-14
---


# Protect Your Identities (ID)

> Attackers sign in rather than break in. These five controls cover how people and machines authenticate, what each identity is able to do, and who watches sign-in activity.

This area holds 5 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [ID1](#id1) | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins | 9 | Tier 1 | S1, S2, S4, S6 |
| [ID2](#id2) | Standing privileges, local admin rights, and privileged accounts across endpoints and cloud | 9 | Tier 1 | S1, S4 |
| [ID3](#id3) | User, service, and machine accounts, API keys, app secrets, and OAuth tokens | 9 | Tier 1 | S4, S5, S6 |
| [ID4](#id4) | Identity provider, directory, and authentication logs | 7 | Tier 2 | S2, S4 |
| [ID5](#id5) | AI tools, agents, copilots, and model integrations, including unmanaged AI | 6 | Tier 3 | S4 |

## ID1

**Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins**

**Business control question.** Does every employee remote, admin, and cloud login require strong verification resistant to phishing, and do the logins you offer customers, partners, and brokers block password guessing and automated attacks?

**Technical control question.** Do you require phishing-resistant authentication (FIDO2, hardware keys, or certificate based) for remote access, administrative access, and all cloud and SaaS applications, with legacy authentication disabled, and do customer, partner, and broker logins enforce MFA, lockout, and bot defense?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 100K to 500K | S1, S2, S4, S6 | [Project 1](../../projects/01-lock-down-every-login.md) (primary), [Project 7](../../projects/07-control-what-vendors-reach.md) (supporting), [Project 9](../../projects/09-test-every-app-and-portal.md) (supporting) |

**Business risk if absent.** Standard MFA is bypassed by modern phishing and token theft. Attackers sign in rather than break in, and AI agents test customer and partner logins at machine speed. Drives cybersecurity, financial, and legal risk.

**Evidence to demand from IT or a vendor.** Authentication method inventory, percent of admins and remote users on phishing-resistant methods, confirmation legacy authentication is disabled, count of exception accounts. Inventory of customer, partner, and broker login surfaces with MFA, lockout, and bot defense status, and the count of external login surfaces without them.

**Weight basis.** CrowdStrike 2026 reports 82 percent of detections were malware free. Microsoft Digital Defense Report 2025 states phishing-resistant MFA blocks over 99 percent of identity based attacks. Marsh McLennan Cyber Risk Intelligence Center, August 27, 2025, found MFA deployments resistant to phishing correlated with 9 percent lower breach likelihood than MFA without phishing resistance, noting positive MFA adoption had by then reached 90 to 100 percent across most organizations, so the remaining differentiator is phishing resistance specifically. KnowBe4 2026 records a 31.4 percent rise in phishing evading secure email gateways, which moves the burden to authentication. Added in v2.1: Shinhan Bank's 2026 breach of 25,729 people's records entered through a loan-broker login outside workforce scope (Herald Business, October 2026). Microsoft recorded more than 151,000 failed ARTEX-driven sign-ins against 327 accounts with no successful sign-in (Microsoft, November 25, 2026).

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Primary |
| NIST CSF 2.0 | PR.AA-02 Identities are proofed and bound to credentials based on the context of interactions | Primary |
| NIST CSF 2.0 | PR.AA-03 Users, services, and hardware are authenticated | Primary |
| ISO/IEC 27002:2022 | 8.5 Secure authentication | Primary |
| ISO/IEC 27002:2022 | 5.16 Identity management | Supporting |
| ISO/IEC 27002:2022 | 5.17 Authentication information | Supporting |
| CIS Controls v8.1 | 6.3 Require MFA for Externally-Exposed Applications | Primary |
| CIS Controls v8.1 | 6.4 Require MFA for Remote Network Access | Primary |
| CIS Controls v8.1 | 6.5 Require MFA for Administrative Access | Primary |
| CIS Controls v8.1 | 5.2 Use Unique Passwords | Supporting |

## ID2

**Standing privileges, local admin rights, and privileged accounts across endpoints and cloud**

**Business control question.** Do employees and contractors get admin access only for the task at hand, instead of holding the access all the time?

**Technical control question.** Do you reduce and tightly control administrative and privileged access, removing standing local admin rights and using just-in-time elevation, including for remote workers and contractors?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 100K to 500K | S1, S4 | [Project 1](../../projects/01-lock-down-every-login.md) (primary) |

**Business risk if absent.** Standing admin turns one compromised user into a full network breach, and the breach moves faster than a help desk ticket. Drives cybersecurity and operational risk.

**Evidence to demand from IT or a vendor.** Count of standing local and privileged admins, just-in-time elevation logs, tiered admin model for identity systems, break glass account controls.

**Weight basis.** Sophos Active Adversary Report 2026 records attackers reaching Active Directory at a median 3.4 hours from access, 70 percent faster than the prior year, while time from the attempt to detection rose 16 percent.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
| NIST CSF 2.0 | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Primary |
| ISO/IEC 27002:2022 | 8.2 Privileged access rights | Primary |
| ISO/IEC 27002:2022 | 5.15 Access control | Supporting |
| ISO/IEC 27002:2022 | 5.18 Access rights | Supporting |
| ISO/IEC 27002:2022 | 8.18 Use of privileged utility programs | Supporting |
| CIS Controls v8.1 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts | Primary |
| CIS Controls v8.1 | 6.5 Require MFA for Administrative Access | Supporting |
| CIS Controls v8.1 | 6.8 Define and Maintain Role-Based Access Control | Supporting |
| CIS Controls v8.1 | 12.8 Establish and Maintain Dedicated Computing Resources for All Administrative Work | Supporting |

## ID3

**User, service, and machine accounts, API keys, app secrets, and OAuth tokens**

**Business control question.** Do you regularly check who and what reaches your systems, remove access nobody needs, and keep the digital keys linking your systems short-lived, out of your code, and usable only from expected places?

**Technical control question.** Do you periodically review user, privileged, service, and machine access to enforce least privilege and individual accounts, replace static API keys and app secrets with short-lived credentials where supported, scan code, images, and pipelines for exposed secrets, restrict service principals and app credentials to expected networks, and alert on credential additions to apps?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 25K to 100K | S4, S5, S6 | [Project 7](../../projects/07-control-what-vendors-reach.md) (supporting), [Project 9](../../projects/09-test-every-app-and-portal.md) (supporting), [Project 10](../../projects/10-find-your-sensitive-data.md) (primary) |

**Business risk if absent.** Stale and excess access is the quiet path to insider and post departure breach, and non human identities usually sit outside the review cycle entirely. Drives cybersecurity, legal, and operational risk. An exposed secret turns into data access in minutes once an AI agent finds the secret.

**Evidence to demand from IT or a vendor.** Access review cadence and records, shared account elimination, service and machine account inventory with owners, rotation, and expiry, percent of workloads on short-lived credentials, secret scanning coverage across repositories, images, and pipelines, network or location restrictions on service principals, alerts on app credential additions, OAuth grant review.

**Weight basis.** Varonis 2025 reports 88 percent of organizations hold stale but enabled ghost user accounts and 52 percent of employees use high risk OAuth applications. DBIR 2026 places credential abuse at 13 percent of initial access, and stolen credentials at 39 percent within the System Intrusion pattern. Promoted to Tier 1 in v2.1. Microsoft observed an AI agent move from a client secret on GitHub to Azure Key Vault data in five minutes (Microsoft, November 25, 2026). One stolen app secret gave unauthorized sign-ins in 173 Microsoft 365 tenants in the ConnectWise Cloud Backup compromise (Huntress, October 2026). Vectra reports VAPOR PANDA agents forging admin access with keys from a 2022 mail server export and reaching an internal network with a VPN key from a 2024 leak (Vectra, December 2, 2026).

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
| NIST CSF 2.0 | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Workbook only |
| ISO/IEC 27002:2022 | 5.16 Identity management | Primary |
| ISO/IEC 27002:2022 | 5.18 Access rights | Primary |
| ISO/IEC 27002:2022 | 5.15 Access control | Supporting |
| ISO/IEC 27002:2022 | 5.17 Authentication information | Supporting |
| ISO/IEC 27002:2022 | 8.3 Information access restriction | Supporting |
| CIS Controls v8.1 | 5.1 Establish and Maintain an Inventory of Accounts | Primary |
| CIS Controls v8.1 | 5.3 Disable Dormant Accounts | Primary |
| CIS Controls v8.1 | 5.5 Establish and Maintain an Inventory of Service Accounts | Primary |
| CIS Controls v8.1 | 5.6 Centralize Account Management | Supporting |
| CIS Controls v8.1 | 6.1 Establish an Access Granting Process | Supporting |
| CIS Controls v8.1 | 6.2 Establish an Access Revoking Process | Supporting |
| CIS Controls v8.1 | 6.8 Define and Maintain Role-Based Access Control | Supporting |

## ID4

**Identity provider, directory, and authentication logs**

**Business control question.** Do you watch login activity for warning signs, such as an unusual sign-in, and keep those records long enough to investigate?

**Technical control question.** Do you centrally collect and actively monitor identity and authentication logs, alert on anomalous sign in and privilege change, and preserve them for a defined period?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | 100K to 500K | S2, S4 | [Project 5](../../projects/05-stop-payment-fraud.md) (supporting), [Project 6](../../projects/06-watch-around-the-clock.md) (supporting) |

**Business risk if absent.** Without identity logs you cannot detect valid account abuse or prove scope to an insurer or regulator. Drives cybersecurity, legal, and operational risk.

**Evidence to demand from IT or a vendor.** Central log platform, monitored identity sources, anomalous sign in alerting, retention period in days, two sample investigations end to end.

**Weight basis.** CrowdStrike 2026 attributes 35 percent of cloud incidents to valid account abuse. Sophos 2026 records missing logs as a leading impediment to investigation, with firewall retention defaults of seven days and in some cases 24 hours.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Supporting |
| NIST CSF 2.0 | DE.CM-03 Personnel activity and technology usage are monitored to find potentially adverse events | Primary |
| NIST CSF 2.0 | PR.PS-04 Log records are generated and made available for continuous monitoring | Primary |
| ISO/IEC 27002:2022 | 8.15 Logging | Primary |
| ISO/IEC 27002:2022 | 8.16 Monitoring activities | Primary |
| ISO/IEC 27002:2022 | 8.17 Clock synchronization | Supporting |
| CIS Controls v8.1 | 8.2 Collect Audit Logs | Primary |
| CIS Controls v8.1 | 8.9 Centralize Audit Logs | Primary |
| CIS Controls v8.1 | 8.10 Retain Audit Logs | Primary |
| CIS Controls v8.1 | 8.4 Standardize Time Synchronization | Supporting |
| CIS Controls v8.1 | 8.5 Collect Detailed Audit Logs | Supporting |
| CIS Controls v8.1 | 8.11 Conduct Audit Log Reviews | Supporting |
| CIS Controls v8.1 | 13.1 Centralize Security Event Alerting | Supporting |

## ID5

**AI tools, agents, copilots, and model integrations, including unmanaged AI**

**Business control question.** Do you know which AI tools your people use, control what company data those tools reach, and block AI tools nobody approved?

**Technical control question.** Do you inventory the AI tools and agents in use, govern their data access and permissions under least privilege, and prohibit and detect unmanaged AI?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 6 | Tier 3 | 25K to 100K | S4 | [Project 10](../../projects/10-find-your-sensitive-data.md) (supporting) |

**Business risk if absent.** Agents with excessive permissions act on data at machine speed and outside policy, and unmanaged tools move data off platform without a log. Drives operational, legal, and cybersecurity risk.

**Evidence to demand from IT or a vendor.** AI and agent inventory, permission and data access scoping per tool, unmanaged AI detection results, named owner, acceptable use policy, agent action logging.

**Weight basis.** Varonis 2025 reports 99 percent of organizations have sensitive data exposed to AI tools, 90 percent have sensitive files exposed to all employees through M365 Copilot, and 98 percent have unverified applications including unsanctioned AI. Cisco 2026 names excessive agency a primary vulnerability category, with 83 percent planning agentic AI and 29 percent feeling ready.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | GV.SC-04 Suppliers are known and prioritized by criticality | Workbook only |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
| NIST CSF 2.0 | ID.AM-02 Inventories of software, services, and systems managed by the organization are maintained | Supporting |
| ISO/IEC 27002:2022 | 5.9 Inventory of information and other associated assets | Supporting |
| ISO/IEC 27002:2022 | 5.10 Acceptable use of information and other associated assets | Supporting |
| ISO/IEC 27002:2022 | 5.15 Access control | Supporting |
| ISO/IEC 27002:2022 | 5.23 Information security for use of cloud services | Supporting |
| ISO/IEC 27002:2022 | 8.3 Information access restriction | Supporting |
| CIS Controls v8.1 | 2.1 Establish and Maintain a Software Inventory | Supporting |
| CIS Controls v8.1 | 2.3 Address Unauthorized Software | Supporting |
| CIS Controls v8.1 | 3.3 Configure Data Access Control Lists | Supporting |
| CIS Controls v8.1 | 6.8 Define and Maintain Role-Based Access Control | Supporting |

Mapping notes: ISO/IEC 27002 has no AI-specific control. ISO/IEC 42001 addresses AI management systems. Mapping is supporting only. CIS Controls v8.1 has no AI-specific safeguard. Mapping is supporting only.

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
