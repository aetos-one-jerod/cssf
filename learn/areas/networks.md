---
title: "CSSF v2.1 area: Protect Your Networks"
slug: networks
category: learn/areas
tags:
  - cssf
  - cybersecurity
  - security-controls
  - networks
last_reviewed: 2026-12-14
---


# Protect Your Networks (NW)

> Validate the internet-facing footprint by scan, filter email, separate traffic, keep logs long enough to investigate, and test the applications the business depends on.

This area holds 5 controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.

| Ref | What the control covers | Weight | Tier | Loss scenarios |
| --- | --- | --- | --- | --- |
| [NW1](#nw1) | Internet facing systems, edge devices, and remote management interfaces | 9 | Tier 1 | S1, S6 |
| [NW2](#nw2) | Email gateway, business email, and message filtering | 6 | Tier 3 | S2 |
| [NW3](#nw3) | Wired, wireless, cloud, remote, guest, vendor, and OT traffic | 7 | Tier 2 | S1 |
| [NW4](#nw4) | Security logs from network, edge, server, and cloud systems, and outbound traffic from servers | 8 | Tier 2 | S1, S5, S6 |
| [NW5](#nw5) | Internet facing and business critical applications, SaaS, APIs, and partner, customer, and employee portals | 9 | Tier 1 | S6 |

## NW1

**Internet facing systems, edge devices, and remote management interfaces**

**Business control question.** Do you check, from the outside, what of the business is visible on the internet, and have you closed remote access points which should not be exposed?

**Technical control question.** Do you validate your internet-facing footprint by external scan rather than from memory, and remove direct exposure of remote access and management interfaces such as RDP?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 25K to 100K | S1, S6 | [Project 4](../../projects/04-know-what-the-internet-sees.md) (primary) |

**Business risk if absent.** A question about unknown assets cannot be answered by the person who does not know about them. Unknown exposure is weaponized within hours. Drives cybersecurity and operational risk.

**Evidence to demand from IT or a vendor.** External attack surface scan output dated within 90 days, delta count against the prior scan, exposed service list with owner and justification, confirmation RDP and management ports are closed or gated.

**Weight basis.** GreyNoise 2026 puts the window from disclosure to exploitation for edge facing infrastructure at hours. VulnCheck 2026 reports all seven 2025 edge ransomware CVEs were enterprise VPN or firewall products.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.AM-01 Inventories of hardware managed by the organization are maintained | Supporting |
| NIST CSF 2.0 | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | Supporting |
| NIST CSF 2.0 | DE.CM-02 The physical environment is monitored to find potentially adverse events | Workbook only |
| ISO/IEC 27002:2022 | 8.20 Networks security | Primary |
| ISO/IEC 27002:2022 | 8.8 Management of technical vulnerabilities | Supporting |
| ISO/IEC 27002:2022 | 8.21 Security of network services | Supporting |
| ISO/IEC 27002:2022 | 8.22 Segregation of networks | Supporting |
| CIS Controls v8.1 | 7.6 Perform Automated Vulnerability Scans of Externally-Exposed Enterprise Assets | Primary |
| CIS Controls v8.1 | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software | Supporting |
| CIS Controls v8.1 | 12.3 Securely Manage Network Infrastructure | Supporting |
| CIS Controls v8.1 | 13.5 Manage Access Control for Remote Assets | Supporting |

## NW2

**Email gateway, business email, and message filtering**

**Business control question.** Does your email system block spoofed senders and screen incoming links and attachments for malware, across email, chat, and other messaging tools?

**Technical control question.** Do you authenticate email with SPF, DKIM, and DMARC at enforcement, and filter malicious links and attachments with sandboxing across email, chat, and collaboration platforms?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 6 | Tier 3 | 25K to 100K | S2 | [Project 5](../../projects/05-stop-payment-fraud.md) (primary) |

**Business risk if absent.** Weak email controls enable phishing and business email compromise. The loss is frequent but rarely produces downtime, which is why the weight sits below the disruption controls. Drives cybersecurity and financial risk.

**Evidence to demand from IT or a vendor.** DMARC policy at reject or quarantine, sandboxing coverage, blocked message reporting, coverage of Teams and Slack style channels, secure email gateway bypass rate.

**Weight basis.** Coalition 2026 puts business email compromise at 31 percent of claims but an average loss of 27,000 dollars, the lowest severity of the major event types. KnowBe4 2026 records a 41 percent rise in Teams based attacks and a 49 percent rise in calendar invite phishing over six months. Mandiant 2026 shows email phishing down to 6 percent of initial infection vectors.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.DS-02 The confidentiality, integrity, and availability of data-in-transit are protected | Supporting |
| NIST CSF 2.0 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Primary |
| NIST CSF 2.0 | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | Supporting |
| ISO/IEC 27002:2022 | 5.14 Information transfer | Primary |
| ISO/IEC 27002:2022 | 6.3 Information security awareness, education and training | Supporting |
| ISO/IEC 27002:2022 | 8.7 Protection against malware | Supporting |
| ISO/IEC 27002:2022 | 8.23 Web filtering | Supporting |
| CIS Controls v8.1 | 9.5 Implement DMARC | Primary |
| CIS Controls v8.1 | 9.6 Block Unnecessary File Types | Primary |
| CIS Controls v8.1 | 9.7 Deploy and Maintain Email Server Anti-Malware Protections | Primary |
| CIS Controls v8.1 | 9.2 Use DNS Filtering Services | Supporting |
| CIS Controls v8.1 | 9.3 Maintain and Enforce Network-Based URL Filters | Supporting |
| CIS Controls v8.1 | 14.2 Train Workforce Members to Recognize Social Engineering Attacks | Supporting |

## NW3

**Wired, wireless, cloud, remote, guest, vendor, and OT traffic**

**Business control question.** Are guest, vendor, remote, and operational systems kept separate from your core business systems, and have you tested whether the separation holds?

**Technical control question.** Do you segment networks so remote, guest, third-party, and operational technology traffic stays isolated from core systems, and do you test the segmentation rather than diagram the design?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 7 | Tier 2 | 100K to 500K | S1 | [Project 4](../../projects/04-know-what-the-internet-sees.md) (supporting) |

**Business risk if absent.** Flat networks let one foothold reach everything, and a diagram is not a test. Drives operational and cybersecurity risk, with safety stakes where OT is present.

**Evidence to demand from IT or a vendor.** Segmentation design, VLAN or microsegmentation policy, results of a segmentation validation test, isolation of guest, vendor, and OT access, east-west traffic controls.

**Weight basis.** DBIR 2026 places ransomware in 48 percent of breaches. Segmentation is a duration and blast radius control rather than an entry control, which places the control in Tier 2.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | Primary |
| NIST CSF 2.0 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Workbook only |
| ISO/IEC 27002:2022 | 8.22 Segregation of networks | Primary |
| ISO/IEC 27002:2022 | 8.20 Networks security | Supporting |
| ISO/IEC 27002:2022 | 8.21 Security of network services | Supporting |
| CIS Controls v8.1 | 12.2 Establish and Maintain a Secure Network Architecture | Primary |
| CIS Controls v8.1 | 13.4 Perform Traffic Filtering Between Network Segments | Primary |
| CIS Controls v8.1 | 3.12 Segment Data Processing and Storage Based on Sensitivity | Supporting |
| CIS Controls v8.1 | 12.4 Establish and Maintain Architecture Diagram(s) | Supporting |
| CIS Controls v8.1 | 13.9 Deploy Port-Level Access Control | Supporting |

## NW4

**Security logs from network, edge, server, and cloud systems, and outbound traffic from servers**

**Business control question.** Do you collect security records from your network, systems, and cloud in one place, keep them long enough to investigate an incident, and stop your servers from sending data to places they have no reason to reach?

**Technical control question.** Do you centrally collect security logs from network, edge, server, and cloud systems, with retention long enough to investigate, have you confirmed edge and firewall retention defaults were raised, do you restrict outbound traffic from production servers to approved destinations, and do you alert on bursts of cloud management and permission-testing calls?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 8 | Tier 2 | 100K to 500K | S1, S5, S6 | [Project 6](../../projects/06-watch-around-the-clock.md) (primary), [Project 9](../../projects/09-test-every-app-and-portal.md) (supporting), [Project 10](../../projects/10-find-your-sensitive-data.md) (supporting) |

**Business risk if absent.** Without preserved logs you cannot detect an intrusion, size the breach, or prove scope to regulators and insurers. Unproven scope means notifying everyone. Drives cybersecurity, legal, and financial risk.

**Evidence to demand from IT or a vendor.** Central log platform, source coverage against GV3 inventory, retention period per source in days, firewall and edge retention setting, two sample investigations end to end. Outbound allow-list for production servers covering webhook, tunneling, file transfer, and unapproved AI services, and alert rules for bursts of cloud control-plane and permission-testing calls. Log storage tamper-protected and separate from the administrator accounts it records.

**Weight basis.** Sophos 2026 names missing logs the second most common impediment in investigations, with retention issues doubling year over year, driven by firewall appliances defaulting to seven days and in some cases 24 hours. Added in v2.1: Mandiant observed an ARTEX intrusion send command output to 491 rotating webhook.site URLs and sweep cloud permissions across 11 resource types in 8 seconds (Google Threat Intelligence Group and Mandiant, October 30, 2026). Huntress found logs altered or removed in an ARTEX-linked intrusion and recommends a separately monitored, tamper-protected log store (Huntress, December 8, 2026).

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Supporting |
| NIST CSF 2.0 | DE.AE-03 Information is correlated from multiple sources | Primary |
| NIST CSF 2.0 | PR.PS-04 Log records are generated and made available for continuous monitoring | Primary |
| ISO/IEC 27002:2022 | 8.15 Logging | Primary |
| ISO/IEC 27002:2022 | 5.28 Collection of evidence | Supporting |
| ISO/IEC 27002:2022 | 8.16 Monitoring activities | Supporting |
| ISO/IEC 27002:2022 | 8.17 Clock synchronization | Supporting |
| CIS Controls v8.1 | 8.1 Establish and Maintain an Audit Log Management Process | Primary |
| CIS Controls v8.1 | 8.2 Collect Audit Logs | Primary |
| CIS Controls v8.1 | 8.3 Ensure Adequate Audit Log Storage | Primary |
| CIS Controls v8.1 | 8.9 Centralize Audit Logs | Primary |
| CIS Controls v8.1 | 8.10 Retain Audit Logs | Primary |
| CIS Controls v8.1 | 8.4 Standardize Time Synchronization | Supporting |
| CIS Controls v8.1 | 8.6 Collect DNS Query Audit Logs | Supporting |
| CIS Controls v8.1 | 8.11 Conduct Audit Log Reviews | Supporting |
| CIS Controls v8.1 | 8.12 Collect Service Provider Logs | Supporting |
| CIS Controls v8.1 | 13.6 Collect Network Traffic Flow Logs | Supporting |

## NW5

**Internet facing and business critical applications, SaaS, APIs, and partner, customer, and employee portals**

**Business control question.** Do you test every public-facing application, including partner, broker, employee, and test systems, for flaws letting outsiders see other people's records, and do your applications limit how fast and how much data anyone pulls out?

**Technical control question.** Do you run a risk-based vulnerability management program for every internet facing and business critical application and API, including partner, customer, employee mobile, and pre-production systems, with authenticated authorization testing for IDOR and authentication bypass, abuse controls such as rate limits, records-per-session alerts, and minimal response fields, and secure development requirements for what you build?

| Weight | Tier | Default cost band | Loss scenarios | Critical projects |
| --- | --- | --- | --- | --- |
| 9 | Tier 1 | 25K to 100K | S6 | [Project 9](../../projects/09-test-every-app-and-portal.md) (primary) |

**Business risk if absent.** Agentic attackers find the forgotten portal, the broker login, and the API with no authentication, then pull records at machine speed. Scanners miss authorization flaws. Drives cybersecurity, operational, legal, and financial risk.

**Evidence to demand from IT or a vendor.** Inventory of every internet-facing application and API reconciled to GV3, including partner, broker, employee mobile, sales-support, and pre-production systems, authenticated authorization testing results within 12 months covering IDOR, authentication bypass, and missing API authentication, rate limits and records-per-session alerts on login, search, and record endpoints, response field minimization, generic error messages to unauthenticated users, secret scan of shipped JavaScript, application scan reports, authenticated testing coverage, remediation SLAs by severity, secure development standard.

**Weight basis.** Promoted to Tier 1 in v2.1. Korean financial firms lost personal data of about 67,000 people in 2026 through SQL injection and authentication bypass in peripheral portals, not core banking (Zscaler ThreatLabz, October 14, 2026). DBIR 2026 identifies Basic Web Application Attacks among the top three patterns across most regions and industries.

**Crosswalk**

| Framework | Reference | Type |
| --- | --- | --- |
| NIST CSF 2.0 | ID.RA-01 Vulnerabilities in assets are identified, validated, and recorded | Primary |
| NIST CSF 2.0 | PR.PS-06 Secure software development practices are integrated, and their performance is monitored throughout the software development life cycle | Primary |
| NIST CSF 2.0 | DE.CM-09 Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events | Supporting |
| ISO/IEC 27002:2022 | 8.8 Management of technical vulnerabilities | Primary |
| ISO/IEC 27002:2022 | 8.25 Secure development life cycle | Supporting |
| ISO/IEC 27002:2022 | 8.26 Application security requirements | Supporting |
| ISO/IEC 27002:2022 | 8.28 Secure coding | Supporting |
| ISO/IEC 27002:2022 | 8.29 Security testing in development and acceptance | Supporting |
| CIS Controls v8.1 | 16.2 Establish and Maintain a Process to Accept and Address Software Vulnerabilities | Primary |
| CIS Controls v8.1 | 16.6 Establish and Maintain a Severity Rating System and Process for Application Vulnerabilities | Primary |
| CIS Controls v8.1 | 13.10 Perform Application Layer Filtering | Supporting |
| CIS Controls v8.1 | 16.1 Establish and Maintain a Secure Application Development Process | Supporting |
| CIS Controls v8.1 | 16.4 Establish and Manage an Inventory of Third-Party Software Components | Supporting |
| CIS Controls v8.1 | 16.5 Use Up-to-Date and Trusted Third-Party Software Components | Supporting |
| CIS Controls v8.1 | 16.12 Implement Code-Level Security Checks | Supporting |
| CIS Controls v8.1 | 16.13 Conduct Application Penetration Testing | Supporting |
| CIS Controls v8.1 | 18.2 Perform Periodic External Penetration Tests | Supporting |

---

[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)
