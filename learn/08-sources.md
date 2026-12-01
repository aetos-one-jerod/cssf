---
title: "CSSF sources and methodology"
slug: sources
category: learn
tags:
  - cssf
  - sources
  - security-reports
last_reviewed: 2026-12-01
---


# Sources and methodology

Every figure used in the workbook appears below with the document of origin. Where a widely repeated figure was not verifiable, the framework cut the figure rather than carry the figure.

## Where to find the reports

Most sources here are annual security reports. [Awesome Annual Security Reports](https://github.com/jacobdjwilson/awesome-annual-security-reports), a curated GitHub list maintained by Jacob Wilson and its contributors, gathers freely available annual security reports in one place and made the research for this framework faster. Thank you to the maintainer and every contributor.

## Source list

| Source | Findings used |
| --- | --- |
| Verizon DBIR 2026 | Exploitation of vulnerabilities is the leading initial access vector at 31 percent, up 55 percent year over year. Ransomware present in 48 percent of breaches, up from 44 percent. Third-party involvement in 48 percent of breaches, up 60 percent after doubling the prior year. Credential abuse at 13 percent of initial access, and stolen credentials at 39 percent within the System Intrusion pattern. Human element in 62 percent of breaches. Only 26 percent of CISA KEV vulnerabilities fully remediated in 2025, down from 38 percent. Only 23 percent of third-party organizations fully remediated missing cloud MFA. Median ransom paid 139,875 dollars, with 69 percent of victims not paying. |
| Sophos Active Adversary Report 2026 | 661 cases from November 2024 to October 2025. 88.10 percent of ransomware deployed during non-business hours, 78.85 percent of exfiltration off hours. Median dwell 2 days for MDR cases against 5 days for IR cases. Attackers reach Active Directory at a median 3.4 hours, 70 percent faster year over year, while time to detection of the attempt rose 16 percent. Exfiltration at 78.83 hours from attack start but only 1.87 hours before detection. Confirmed exfiltration in 49.77 percent of ransomware cases. Missing logs the second most common investigative impediment, driven by firewall retention defaults of seven days and in some cases 24 hours. 13 percent of identified Windows Server versions end of life, with 27 percent approaching. |
| Coalition Cyber Claims Report 2026 | Global claims frequency 1.54 percent, up 3 percent. Global claims severity down 19 percent to an average loss of 116,000 dollars. Business email compromise 31 percent of claims, frequency 0.47 percent, average loss 27,000 dollars. Funds transfer fraud 27 percent of claims, average loss 141,000 dollars. Ransomware frequency flat at 0.32 percent, average loss 262,000 dollars. |
| Veeam Data Trust and Resilience Report 2026 | Survey of more than 900 security leaders. 90 percent highly to extremely confident of recovering within defined RTOs. Only 28 percent of organizations suffering operational loss or encryption fully recovered their data. 29 percent ended with data loss, downtime, or business disruption. 38 percent experienced extended downtime of critical systems. Nearly 3 in 10 had a cyber incident causing data loss, downtime, or disruption in 12 months. |
| Mandiant M-Trends 2026 | Exploits the top initial infection vector for a sixth year at 32 percent. Voice phishing second at 11 percent. Email phishing down to 6 percent from 14 percent. Global median dwell time risen to 14 days from 11, driven by espionage and DPRK IT worker operations. Access handoffs between actors observed in under 30 seconds. Ransomware targeting backups, identity, and virtualization to deny recovery. |
| CrowdStrike Global Threat Report 2026 | 82 percent of detections malware free. Valid account abuse in 35 percent of cloud incidents. Identity centric cross-domain intrusion as the dominant pattern. |
| Varonis State of Data Security 2025 | 90 percent of organizations have exposed sensitive cloud data. 88 percent have stale but enabled ghost users. 98 percent have unverified applications including unsanctioned AI, averaging 1,200 unofficial apps. 52 percent of employees use high risk OAuth apps. 99 percent have sensitive data exposed to AI tools. 90 percent have sensitive files exposed to all employees through M365 Copilot. 100 percent have at least one account able to export all data. 66 percent have cloud data exposed to anonymous users. |
| SecurityScorecard Supply Chain 2026 | 78 percent of organizations cover under 50 percent of their total vendor ecosystem. 90 percent remain confident operations would continue seamlessly through a critical vendor incident. 55 percent still coordinate with vendors during a breach by phone, meeting, or email. 60 percent take eight days or more to remediate a high severity issue. Only 9 percent oversee more than three quarters of their ecosystem. |
| VulnCheck State of Exploitation: Network Edge 2026 | 42.5 percent of 2025 exploited vulnerabilities affected end of life or likely end of life edge devices. All seven edge ransomware CVEs were enterprise VPN or firewall products. |
| GreyNoise State of the Edge 2026 | Window from disclosure to exploitation compressed to hours for edge facing infrastructure. |
| NetDiligence Cyber Claims Study 2025 | 98 percent of claims came from organizations under 2 billion dollars in revenue, totalling 2.4 billion dollars. Ransomware and business email compromise the two leading causes of loss, near 55 percent of SME claims in 2024. 4 percent of SME claims exceeded 1 million dollars. Large companies at 2 percent of claims drove 51 percent of total incident cost. Insurer payouts covered 69 percent of incident cost for SMEs and 27 percent for large companies. |
| KnowBe4 Phishing Threat Trends Volume 7, 2026 | 85.8 percent of phishing attacks AI driven over six months. 41 percent rise in Teams based attacks. 49 percent rise in calendar invite phishing. 31.4 percent increase in phishing evading secure email gateways. |
| Cisco State of AI Security 2026 | 83 percent of organizations plan agentic AI while 29 percent feel ready. Excessive agency named a primary vulnerability category. Agent protocols an unmonitored attack surface. |
| Microsoft Digital Defense Report 2025 | Phishing-resistant MFA blocks over 99 percent of identity based attacks. |
| WEF Global Cybersecurity Outlook 2026 | CEOs rank cyber enabled fraud their top concern while CISOs rank ransomware and supply chain resilience, a divergence between boardroom and front line priorities. |
| Marsh McLennan, Using Data to Prioritize Cybersecurity Investments (April 6, 2023) | Automated configuration hardening techniques correlated with organizations being nearly six times less likely to have a cyber incident, the largest effect of any of the twelve controls studied. Top five controls by effectiveness: hardening techniques, privileged access management, endpoint detection and response, logging and monitoring, and patched systems. |
| Marsh McLennan Cyber Risk Intelligence Center report (August 27, 2025) | Each 25 percentage point jump in EDR deployment across workstations and laptops correlated with an additional 10 percent decrease in breach likelihood. Phishing-resistant MFA correlated with 9 percent lower breach likelihood than non-resistant MFA. Incident response planning ranked fourth of twelve controls by effectiveness, behind EDR, logging and monitoring, and awareness and phishing testing, with no percentage figure published for the control. Findings are correlational, drawn from Marsh's Cyber Self-Assessment paired against claims data, and are not adjusted for a control group. |
| FBI IC3 2025 Annual Report | 1,008,597 complaints and 20.877 billion dollars in reported losses across all of internet-enabled crime, up 26 percent year over year. Investment fraud the largest loss category at 8.6 billion dollars, driven substantially by cryptocurrency investment scams at 7.2 billion dollars. BEC held near 3 billion dollars in reported losses across 24,768 complaints. Over 22,000 complaints carried a reported AI nexus with adjusted losses exceeding 893 million dollars, including voice cloning in BEC, distress and grandparent scams, and investment fraud, and voice or video spoofing during remote job interviews aimed at network access. This is victim-reported crime data across the general public and all business sizes, not enterprise breach telemetry or claims data from insured organizations, and is used in this workbook to confirm fraud pattern existence and growth rather than to derive control weights. |
| NIST CSF 2.0 | Reference framework for the crosswalk. Six functions: Govern, Identify, Protect, Detect, Respond, Recover. |
| CISA Cross-Sector Cybersecurity Performance Goals 2.0 | Voluntary baseline goals used in the crosswalk. Mapping is directional and should be confirmed against the current CPG release before publication. |
| FBI Operation Winter SHIELD | Ten key cyber defenses. Launched January 28, 2026. Voluntary, no regulatory force. Retained in v2.0 as a supporting reference only, not as a weighting input, because the campaign has a limited shelf life and carries no published effect data. |
| SEC Form 10-K risk categories | Financial and Economic, Cybersecurity and Data Privacy, Legal and Regulatory, Operational and Strategic, Market and Competitive, Geopolitical and Environmental. |
| IBM and Ponemon Institute, Cost of a Data Breach Report 2026 | Global average breach cost of 4.99 million dollars, up 12 percent. United States average of 11.5 million dollars, a record. Mean time to identify and contain a breach of 247 days. Phishing was the top initial attack vector for the fourth year in a row. AI-driven attacks rose 56 percent and added 1 million dollars on average per breach. Security teams using AI and automation extensively cut breach time by 65 days and cost by 1.93 million dollars. Used for context in the repository. Not a weighting input. |

## Honesty note

Insurance and telemetry findings are correlations from claims, incident response casework, and self-reported survey data. They are not proof of cause. Treat weights as priorities rather than guarantees.

[Back to the learning index](00-start-here.md)
