---
title: "CSSF v2.1 area: Protect Your Devices"
slug: devices
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - devices
last_reviewed: 2026-12-14
---


# Protect Your Devices (DV)

> Know every device and workload, build each one to a standard, keep each one updated, and retire what the vendor no longer supports.

This area holds 5 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [DV1](#dv1) | Laptops, workstations, servers, mobile, remote, and BYOD devices | 9 | Tier 1 | None |
| [DV2](#dv2) | Operating systems, applications, and server and cloud workloads | 9 | Tier 1 | S1 |
| [DV3](#dv3) | Server, workload, cloud, and identity system configuration | 7 | Tier 2 | S4 |
| [DV4](#dv4) | End of life operating systems, applications, and edge hardware | 7 | Tier 2 | None |
| [DV5](#dv5) | Change, release, third-party agent and firmware updates, and your own build pipelines and customer-facing pages | 6 | Tier 3 | S3 |

## DV1

**Laptops, workstations, servers, mobile, remote, and BYOD devices**

**Business control question.** Is every laptop, phone, and server your people use for work protected by software which detects and stops attacks, including personal devices?

**Technical control question.** Do you run endpoint detection and response on every workstation, laptop, server, and mobile device, including remote and personally owned devices used for work?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 100K to 500K | None | [Project 6](../../projects/06-watch-around-the-clock.md) (primary) |

**Business risk if absent.** Partial coverage is the normal failure. Attackers land on the uncovered fraction. Drives cybersecurity, operational, and financial risk.

**Evidence to demand from IT or a vendor.** EDR coverage as agents deployed divided by GV3 inventory count, by device class, including contractor and BYOD devices, plus agent health and tamper protection status. EDR count reconciled against network discovery, including VPN gateways, appliances, container hosts, and older Linux servers.

**Weight basis.** Deployment findings apply full value only at full coverage, which is why this control scores on measured coverage rather than a yes. Marsh McLennan Cyber Risk Intelligence Center, August 27, 2025, found each 25 percentage point jump in EDR deployment across workstations and laptops correlated with an additional 10 percent decrease in breach likelihood, and ranked EDR the second most effective of twelve tracked controls. DBIR 2026 places ransomware in 48 percent of breaches, up from 44 percent. Added in v2.1: Vectra reports ARTEX operators directing agents to Windows hosts with no endpoint sensor, and names VPN gateways, old Linux servers, container hosts, and appliances as typical unprotected targets (Vectra, December 2, 2026).

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Primary |
| NIST CSF 2.0 | PR.PS-05 Installation and execution of unauthorized software are prevented | Supporting |
| NIST CSF 2.0 | DE.AE-02 Potentially adverse events are analyzed to better understand associated activities | Primary |
| ISO/IEC 27002:2022 | 8.1 User endpoint devices | Primary |
| ISO/IEC 27002:2022 | 8.7 Protection against malware | Primary |
| ISO/IEC 27002:2022 | 8.16 Monitoring activities | Supporting |
| CIS Controls v8.1 | 10.1 Deploy and Maintain Anti-Malware Software | Primary |
| CIS Controls v8.1 | 10.6 Centrally Manage Anti-Malware Software | Primary |
| CIS Controls v8.1 | 10.7 Use Behavior-Based Anti-Malware Software | Primary |
| CIS Controls v8.1 | 10.2 Configure Automatic Anti-Malware Signature Updates | Supporting |
| CIS Controls v8.1 | 10.5 Enable Anti-Exploitation Features | Supporting |
| CIS Controls v8.1 | 13.2 Deploy a Host-Based Intrusion Detection Solution | Supporting |
| CIS Controls v8.1 | 13.7 Deploy a Host-Based Intrusion Prevention Solution | Supporting |

## DV2

**Operating systems, applications, and server and cloud workloads**

**Business control question.** Do you fix known, actively exploited security holes on a set schedule, within 48 hours for anything facing the internet, and do you track whether the fix is complete, not partly done?

**Technical control question.** Do you patch on a risk-based schedule with a defined SLA for CISA Known Exploited Vulnerabilities, remediate or virtually patch internet-facing flaws on the KEV list or with a public exploit within 48 hours, and measure the percent of KEV items fully remediated rather than partially remediated?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 100K to 500K | S1 | [Project 3](../../projects/03-fix-the-flaws-attackers-use.md) (primary), [Project 4](../../projects/04-know-what-the-internet-sees.md) (supporting) |

**Business risk if absent.** Exploitation is the leading way in, and partial remediation leaves the exploited instance live. Drives cybersecurity, operational, and financial risk.

**Evidence to demand from IT or a vendor.** Percent of KEV entries fully remediated, median days to full remediation, count of partially remediated CVEs, patch SLA by severity, cloud workload scan coverage. Percent of internet-facing KEV or public-exploit flaws fixed or virtually patched within 48 hours.

**Weight basis.** DBIR 2026 puts exploitation of vulnerabilities at 31 percent of initial access, up 55 percent year over year, and reports only 26 percent of CISA KEV vulnerabilities fully remediated in 2025, down from 38 percent, with 16 percent unremediated. Added in v2.1: CrowdStrike 2026 Threat Hunting Report found 88 percent of observed exploitation of flaws with a public proof of concept occurred within 48 hours of release in the first half of 2026.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.RA-01 Vulnerabilities in assets are identified, validated, and recorded | Primary |
| NIST CSF 2.0 | ID.RA-06 Risk responses are chosen, prioritized, planned, tracked, and communicated | Workbook only |
| NIST CSF 2.0 | PR.PS-02 Software is maintained, replaced, and removed commensurate with risk | Primary |
| ISO/IEC 27002:2022 | 8.8 Management of technical vulnerabilities | Primary |
| ISO/IEC 27002:2022 | 5.7 Threat intelligence | Supporting |
| ISO/IEC 27002:2022 | 8.19 Installation of software on operational systems | Supporting |
| ISO/IEC 27002:2022 | 8.32 Change management | Supporting |
| CIS Controls v8.1 | 7.1 Establish and Maintain a Vulnerability Management Process | Primary |
| CIS Controls v8.1 | 7.2 Establish and Maintain a Remediation Process | Primary |
| CIS Controls v8.1 | 7.3 Perform Automated Operating System Patch Management | Primary |
| CIS Controls v8.1 | 7.4 Perform Automated Application Patch Management | Primary |
| CIS Controls v8.1 | 7.7 Remediate Detected Vulnerabilities | Primary |
| CIS Controls v8.1 | 2.2 Ensure Authorized Software is Currently Supported | Supporting |
| CIS Controls v8.1 | 7.5 Perform Automated Vulnerability Scans of Internal Enterprise Assets | Supporting |
| CIS Controls v8.1 | 7.6 Perform Automated Vulnerability Scans of Externally-Exposed Enterprise Assets | Supporting |

## DV3

**Server, workload, cloud, and identity system configuration**

**Business control question.** Do your servers, cloud systems, and login systems follow a documented security setup standard, and do you check for drift from the standard?

**Technical control question.** Do you apply documented hardening baselines such as CIS Benchmarks to devices, servers, cloud workloads, and identity systems, and check for configuration drift?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | 25K to 100K | S4 | [Project 3](../../projects/03-fix-the-flaws-attackers-use.md) (primary) |

**Business risk if absent.** Default and drifted configuration is the cheapest path in and the cheapest to close. Drives cybersecurity and operational risk.

**Evidence to demand from IT or a vendor.** Baseline standard in use, CIS-CAT or OpenSCAP scores by system class, drift detection results and mean time to correct, cloud security posture findings.

**Weight basis.** Marsh McLennan Cyber Risk Analytics Center, Using Data to Prioritize Cybersecurity Investments, April 6, 2023: organizations using automated hardening techniques which apply baseline security configurations to servers and operating systems are nearly six times less likely to have a cyber incident than organizations which do not, the largest effect of any control studied. Held at Tier 2 rather than Tier 1 because the figure is a claims correlation with budget, staffing, and sector as unseparated confounders, not a controlled effect.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.PS-01 Configuration management practices are established and applied | Primary |
| NIST CSF 2.0 | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | Workbook only |
| ISO/IEC 27002:2022 | 8.9 Configuration management | Primary |
| ISO/IEC 27002:2022 | 8.1 User endpoint devices | Supporting |
| ISO/IEC 27002:2022 | 8.19 Installation of software on operational systems | Supporting |
| CIS Controls v8.1 | 4.1 Establish and Maintain a Secure Configuration Process | Primary |
| CIS Controls v8.1 | 4.2 Establish and Maintain a Secure Configuration Process for Network Infrastructure | Primary |
| CIS Controls v8.1 | 4.6 Securely Manage Enterprise Assets and Software | Supporting |
| CIS Controls v8.1 | 4.7 Manage Default Accounts on Enterprise Assets and Software | Supporting |
| CIS Controls v8.1 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software | Supporting |

## DV4

**End of life operating systems, applications, and edge hardware**

**Business control question.** Do you track software and equipment no longer supported by its maker, and retire or wall off the equipment on a set schedule?

**Technical control question.** Do you track end of life operating systems, applications, and edge devices, and retire or isolate them on a defined schedule?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | Over 500K | None | [Project 3](../../projects/03-fix-the-flaws-attackers-use.md) (supporting), [Project 4](../../projects/04-know-what-the-internet-sees.md) (primary) |

**Business risk if absent.** End of life technology carries permanent unpatched holes and is disproportionately represented in real exploitation. Drives operational, financial, and cybersecurity risk.

**Evidence to demand from IT or a vendor.** Inventory with support end dates, retirement schedule with budget attached, isolation controls for anything past end of life, count of end of life systems reachable from the internet.

**Weight basis.** VulnCheck 2026 attributes 42.5 percent of 2025 exploited vulnerabilities to end of life or likely end of life edge devices. Sophos 2026 found 13 percent of identified Windows Server versions already end of life with a further 27 percent approaching end of life.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.AM-08 Systems, hardware, software, services, and data are managed throughout their life cycles | Supporting |
| NIST CSF 2.0 | PR.PS-02 Software is maintained, replaced, and removed commensurate with risk | Primary |
| ISO/IEC 27002:2022 | 5.9 Inventory of information and other associated assets | Supporting |
| ISO/IEC 27002:2022 | 8.8 Management of technical vulnerabilities | Supporting |
| ISO/IEC 27002:2022 | 8.9 Configuration management | Supporting |
| CIS Controls v8.1 | 2.2 Ensure Authorized Software is Currently Supported | Primary |
| CIS Controls v8.1 | 12.1 Ensure Network Infrastructure is Up-to-Date | Primary |
| CIS Controls v8.1 | 1.1 Establish and Maintain Detailed Enterprise Asset Inventory | Supporting |
| CIS Controls v8.1 | 2.1 Establish and Maintain a Software Inventory | Supporting |
| CIS Controls v8.1 | 9.1 Ensure Use of Only Fully Supported Browsers and Email Clients | Supporting |

Mapping notes: ISO/IEC 27002 has no dedicated end-of-life control. Mapping is supporting only.

## DV5

**Change, release, third-party agent and firmware updates, and your own build pipelines and customer-facing pages**

**Business control question.** Do you test software and firmware updates before they go live, with a way to undo them, hold outside providers to the same standard, and know when someone tampers with your own software builds or the pages your customers see?

**Technical control question.** Do you test, stage, and stage-roll third-party agent, firmware, and application updates with a proven rollback path, require the same of managed providers pushing changes into your environment, protect your own build and deployment pipelines against tampering, and monitor scripts on customer-facing pages for unauthorized changes?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 6 | Tier 3 | Process only (under 25K) | S3 | [Project 3](../../projects/03-fix-the-flaws-attackers-use.md) (supporting), [Project 9](../../projects/09-test-every-app-and-portal.md) (supporting) |

**Business risk if absent.** More mid-market downtime comes from your own changes and vendor pushes than from adversaries. A global vendor update with no staging is an unmanaged single point of failure. Drives operational and financial risk. An attacker inside your build pipeline ships code to every customer.

**Evidence to demand from IT or a vendor.** Change approval records, staged rollout policy for security agents and firmware, documented and exercised rollback, contractual staging rights with managed providers, count of unplanned outages caused by change in the last 12 months. Access controls and verified builds on your own build and deployment pipelines, pipeline change alerts, script integrity monitoring on checkout and login pages, and the last review of unauthorized script alerts.

**Weight basis.** New in version 2. No control in previous versions addressed self-inflicted or vendor-inflicted outage, despite disruption being the framework's stated target. Added in v2.1: Huntress documented an ARTEX-linked intrusion which tampered with a build and deployment pipeline and planted a checkout skimmer restored by persistence (Huntress, December 8, 2026).

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.PS-01 Configuration management practices are established and applied | Primary |
| NIST CSF 2.0 | ID.RA-07 Changes and exceptions are managed, assessed for risk impact, recorded, and tracked | Primary |
| NIST CSF 2.0 | GV.SC-07 The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship | Supporting |
| ISO/IEC 27002:2022 | 8.32 Change management | Primary |
| ISO/IEC 27002:2022 | 5.22 Monitoring, review and change management of supplier services | Supporting |
| ISO/IEC 27002:2022 | 8.19 Installation of software on operational systems | Supporting |
| ISO/IEC 27002:2022 | 8.31 Separation of development, test and production environments | Supporting |
| CIS Controls v8.1 | 7.4 Perform Automated Application Patch Management | Supporting |
| CIS Controls v8.1 | 15.6 Monitor Service Providers | Supporting |
| CIS Controls v8.1 | 16.8 Separate Production and Non-Production Systems | Supporting |

Mapping notes: CIS Controls v8.1 has no change management safeguard. Mapping is supporting only.

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
