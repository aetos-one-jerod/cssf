---
title: "CSSF weights and validation"
slug: weights-and-validation
category: learn
tags:
  - cssf
  - methodology
  - validation
last_reviewed: 2026-12-01
---


# Weights and validation

Every weight traces to a document. Weights are ordinal priorities derived from measured prevalence, measured duration effects, and claims severity. They are correlational. They are not causal.

## How the weights work

| Topic | Note |
| --- | --- |
| Scale | 1 to 10. v2.0 used 3 to 5, which permitted at most 1.67 times differentiation while the underlying evidence spans a far wider range. A scale which asserts differentiation and then removes the differentiation is worse than no scale. |
| Tier 1, weight 9 to 10 | Controls where the evidence shows a direct effect on whether a disruption happens or how long the disruption lasts. Ten controls. A gap in any one caps reported readiness at 60 percent. |
| Tier 2, weight 7 to 8 | Controls with measured contribution to loss frequency or duration, but where the effect is mediated by other controls. |
| Tier 3, weight 4 to 6 | Foundational, regulatory, or emerging controls. Real contribution, mostly to cost of loss rather than to occurrence or duration. |
| Removed from v2.0 | Four control-effect figures attributed to carrier studies (a six times reduction from configuration hardening, a 10 percent reduction per 25 percent EDR deployment, a 9 percent reduction from phishing-resistant over standard MFA, and a 13 percent reduction in material event likelihood from exercise programs) were not traceable to a locatable primary source during this revision. They no longer appear in any weight rationale. Reinstate any of them with a full citation if the source is located. |
| What weights are not | They are not effect sizes. They are not probabilities. They are a defensible ordering of where to spend next, and they should be adjusted to your own risk appetite and sector. |
| Known confounders | Every control study available to this framework draws on organizations which chose to implement the control. Budget, staffing, sector, and management attention travel with the control and are not separated out. Coalition 2026 also reports global severity down 19 percent year over year, so improvement following adoption cannot be attributed to adoption without a control group. |

## Weights by control

| Ref | Tier | Weight | Source behind the weight |
| --- | --- | --- | --- |
| GV1 | Tier 3 | 6 | WEF Global Cybersecurity Outlook 2026 records divergent CEO and CISO risk priorities, with CEOs ranking cyber enabled fraud first and CISOs ranking ransomware and supply chain first. Divergence at the top is a governance failure, not a technical one. |
| GV2 | Tier 2 | 8 | NetDiligence 2025 shows loss concentration: 4 percent of SME claims exceeded 1 million dollars, and large companies at 2 percent of claims drove 51 percent of total incident cost. Enterprise wide averages hide the tail. |
| GV3 | Tier 1 | 9 | DBIR 2026 puts exploitation of vulnerabilities at 31 percent of initial access, up 55 percent year over year. VulnCheck 2026 attributes 42.5 percent of 2025 exploited vulnerabilities to end of life or likely end of life edge devices. Both failures start as inventory failures. |
| GV4 | Tier 2 | 7 | NetDiligence 2025 reports insurer payouts covered 69 percent of total incident cost for organizations under 2 billion dollars in revenue and 27 percent for large companies. Coalition 2026 puts average loss at 116,000 dollars globally and 262,000 dollars for ransomware. |
| ID1 | Tier 1 | 9 | CrowdStrike 2026 reports 82 percent of detections were malware free. Microsoft Digital Defense Report 2025 states phishing-resistant MFA blocks over 99 percent of identity based attacks. Marsh McLennan Cyber Risk Intelligence Center, August 27, 2025, found MFA deployments resistant to phishing correlated with 9 percent lower breach likelihood than MFA without phishing resistance, noting positive MFA adoption had by then reached 90 to 100 percent across most organizations, so the remaining differentiator is phishing resistance specifically. KnowBe4 2026 records a 31.4 percent rise in phishing evading secure email gateways, which moves the burden to authentication. |
| ID2 | Tier 1 | 9 | Sophos Active Adversary Report 2026 records attackers reaching Active Directory at a median 3.4 hours from access, 70 percent faster than the prior year, while time from the attempt to detection rose 16 percent. |
| ID3 | Tier 2 | 7 | Varonis 2025 reports 88 percent of organizations hold stale but enabled ghost user accounts and 52 percent of employees use high risk OAuth applications. DBIR 2026 places credential abuse at 13 percent of initial access, and stolen credentials at 39 percent within the System Intrusion pattern. |
| ID4 | Tier 2 | 7 | CrowdStrike 2026 attributes 35 percent of cloud incidents to valid account abuse. Sophos 2026 records missing logs as a leading impediment to investigation, with firewall retention defaults of seven days and in some cases 24 hours. |
| ID5 | Tier 3 | 6 | Varonis 2025 reports 99 percent of organizations have sensitive data exposed to AI tools, 90 percent have sensitive files exposed to all employees through M365 Copilot, and 98 percent have unverified applications including unsanctioned AI. Cisco 2026 names excessive agency a primary vulnerability category, with 83 percent planning agentic AI and 29 percent feeling ready. |
| DV1 | Tier 1 | 9 | Deployment findings apply full value only at full coverage, which is why this control scores on measured coverage rather than a yes. Marsh McLennan Cyber Risk Intelligence Center, August 27, 2025, found each 25 percentage point jump in EDR deployment across workstations and laptops correlated with an additional 10 percent decrease in breach likelihood, and ranked EDR the second most effective of twelve tracked controls. DBIR 2026 places ransomware in 48 percent of breaches, up from 44 percent. |
| DV2 | Tier 1 | 9 | DBIR 2026 puts exploitation of vulnerabilities at 31 percent of initial access, up 55 percent year over year, and reports only 26 percent of CISA KEV vulnerabilities fully remediated in 2025, down from 38 percent, with 16 percent unremediated. |
| DV3 | Tier 2 | 7 | Marsh McLennan Cyber Risk Analytics Center, Using Data to Prioritize Cybersecurity Investments, April 6, 2023: organizations using automated hardening techniques which apply baseline security configurations to servers and operating systems are nearly six times less likely to have a cyber incident than organizations which do not, the largest effect of any control studied. Held at Tier 2 rather than Tier 1 because the figure is a claims correlation with budget, staffing, and sector as unseparated confounders, not a controlled effect. |
| DV4 | Tier 2 | 7 | VulnCheck 2026 attributes 42.5 percent of 2025 exploited vulnerabilities to end of life or likely end of life edge devices. Sophos 2026 found 13 percent of identified Windows Server versions already end of life with a further 27 percent approaching end of life. |
| DV5 | Tier 3 | 6 | New in v2.0. No control in previous versions addressed self-inflicted or vendor-inflicted outage, despite disruption being the framework's stated target. |
| NW1 | Tier 1 | 9 | GreyNoise 2026 puts the window from disclosure to exploitation for edge facing infrastructure at hours. VulnCheck 2026 reports all seven 2025 edge ransomware CVEs were enterprise VPN or firewall products. |
| NW2 | Tier 3 | 6 | Coalition 2026 puts business email compromise at 31 percent of claims but an average loss of 27,000 dollars, the lowest severity of the major event types. KnowBe4 2026 records a 41 percent rise in Teams based attacks and a 49 percent rise in calendar invite phishing over six months. Mandiant 2026 shows email phishing down to 6 percent of initial infection vectors. |
| NW3 | Tier 2 | 7 | DBIR 2026 places ransomware in 48 percent of breaches. Segmentation is a duration and blast radius control rather than an entry control, which places the control in Tier 2. |
| NW4 | Tier 2 | 8 | Sophos 2026 names missing logs the second most common impediment in investigations, with retention issues doubling year over year, driven by firewall appliances defaulting to seven days and in some cases 24 hours. |
| NW5 | Tier 2 | 7 | DBIR 2026 identifies Basic Web Application Attacks among the top three patterns across most regions and industries, alongside System Intrusion and Social Engineering. |
| DA1 | Tier 1 | 10 | Mandiant 2026 documents ransomware deliberately targeting backups, identity, and virtualization to deny recovery. Veeam 2026 reports only 28 percent of organizations hit by operational loss or encryption incidents fully recovered their data. DBIR 2026 places ransomware in 48 percent of breaches. |
| DA2 | Tier 3 | 5 | Weight set at Tier 3 because encryption addresses disclosure cost rather than operational disruption. Ransomware operators exfiltrate through authorized sessions, where data at rest encryption offers no protection. Sophos 2026 confirms exfiltration in 49.77 percent of ransomware cases. |
| DA3 | Tier 2 | 8 | Varonis 2025 reports 90 percent of organizations have exposed sensitive cloud data, 90 percent have sensitive files exposed to all employees through Copilot, 100 percent have at least one account able to export all data, and 66 percent have cloud data exposed to anonymous users. |
| DA4 | Tier 3 | 6 | Coalition 2026 puts business email compromise at 31 percent of claims with an average loss of 27,000 dollars, and funds transfer fraud at 27 percent of claims with an average loss of 141,000 dollars. High frequency, low disruption, which places the weight in Tier 3. Corrected in v2.0: v2.0 described these as among the costliest claims. FBI IC3 2025 Annual Report: businesses reported over 30 million dollars in BEC losses with a confirmed AI nexus, primarily voice cloning used to request a wire payment, which is why the control now names the callback number source as the control point rather than the callback itself. |
| DA5 | Tier 3 | 5 | Weight set at Tier 3 as a cost-of-loss control rather than a frequency or duration control. Its effect appears in post incident legal and notification spend, which NetDiligence 2025 tracks within crisis services costs. |
| PE1 | Tier 2 | 8 | Mandiant 2026 ranks voice phishing the second most common initial infection vector at 11 percent, while email phishing fell to 6 percent. DBIR 2026 places the human element in 62 percent of breaches and pretexting at 6 percent of initial access. KnowBe4 2026 reports 85.8 percent of phishing attacks were AI driven over six months. FBI IC3 2025 Annual Report: over 22,000 complaints reported an AI nexus with adjusted losses exceeding 893 million dollars, including voice cloning used in BEC, distress or grandparent scams, and investment fraud, and identifies finance and executive-adjacent staff as the consistent target population. |
| PE2 | Tier 2 | 8 | Set at Tier 2. Marsh McLennan Cyber Risk Intelligence Center, August 27, 2025, ranked incident response planning fourth among twelve tracked controls in reducing breach claim likelihood, behind EDR, logging and monitoring, and awareness and phishing testing, and noted planning also drives secondary gains in security behavior and control implementation. No percentage reduction was published for this control, the earlier v2.0 workbook's 13 percent figure does not appear in the source and has been removed rather than corrected. Weight reflects the ordinal ranking, not an unverified statistic. |
| PE3 | Tier 3 | 6 | Mandiant 2026 attributes part of the rise in global median dwell time to 14 days to DPRK IT worker operations. Varonis 2025 reports 88 percent of organizations carry stale but enabled ghost user accounts. FBI IC3 2025 Annual Report documents voice and video spoofing during remote job interviews, noting audio and lip movement misalignment as an observable indicator, with the goal typically network access rather than direct financial loss. |
| PE4 | Tier 3 | 5 | Set at Tier 3 because the underlying protection is delivered by ID1, DV1, and DA2 measured at full coverage. This control exists to stop remote and BYOD populations being excluded from those denominators. |
| PA1 | Tier 1 | 9 | DBIR 2026 reports third-party involvement in 48 percent of breaches, up 60 percent year over year after doubling the year before, and finds only 23 percent of third-party organizations fully remediated missing or improperly secured cloud MFA. SecurityScorecard 2026 reports 78 percent of organizations cover under 50 percent of their vendor ecosystem while 90 percent remain confident of seamless continuity. |
| PA2 | Tier 2 | 8 | CrowdStrike 2026 attributes 35 percent of cloud incidents to valid account abuse. Varonis 2025 reports 52 percent of employees use high risk OAuth applications, the same integration path vendors use. |
| PA3 | Tier 3 | 4 | Set at Tier 3 for the general population. Where operational technology is present, the Sector Overlay tab replaces this control with a scored OT control set at Tier 1 and Tier 2 weights. |
| PA4 | Tier 2 | 8 | New in v2.0. DBIR 2026 places third-party involvement at 48 percent of breaches. SecurityScorecard 2026 reports 90 percent of leaders believe operations would continue seamlessly through a critical vendor incident while 78 percent cover under half their ecosystem, which is a confidence gap rather than a capability. |
| PA5 | Tier 2 | 7 | New in v2.0. SecurityScorecard 2026 reports 55 percent of organizations still coordinate with vendors during a breach by phone, meeting, or email, and 60 percent take eight days or more to remediate a high severity issue. |
| UP1 | Tier 1 | 10 | Sophos 2026 reports 88.10 percent of ransomware was deployed during non-business hours and 78.85 percent of exfiltration occurred off hours, and records median dwell of 2 days for managed detection cases against 5 days for reactive incident response cases. Mandiant 2026 documents access handoffs between actors in under 30 seconds. |
| UP2 | Tier 1 | 9 | Veeam 2026 reports 90 percent of security leaders were highly to extremely confident of recovering inside their defined RTOs, while only 28 percent of organizations suffering operational loss or encryption fully recovered their data, 29 percent ended with data loss, downtime, or business disruption, and 38 percent experienced extended downtime of critical systems. |
| UP3 | Tier 2 | 7 | New in v2.0. Veeam 2026 reports 38 percent of organizations experienced extended downtime of critical systems, which is the exposure this control addresses directly and no v2.0 control addressed at all. |
| UP4 | Tier 2 | 7 | New in v2.0. Mandiant 2026 documents ransomware targeting identity and virtualization management, which are dependencies rather than assets and are routinely missing from recovery plans. |
| UP5 | Tier 2 | 7 | New in v2.0, splitting execution capability from PE2 exercise. Coalition 2026 shows active claims management stabilizing loss trends, with global severity down 19 percent year over year to an average of 116,000 dollars. |

## Validation method

Version 2.0 made an effectiveness claim with no test attached. These three tests would falsify the framework.

### V1. Retrospective validity

**Method.** Score ten documented incidents against v2.0 using only facts publicly known before the incident date. Report how many would have scored above 70 percent enterprise readiness, and how many would have been caught by the floor rules or a scenario minimum.

**Cases or metric.** Candidate cases: KNP Logistics, Sensata Technologies, Change Healthcare, MGM Resorts, Clorox, Anchor Industries, plus four mid-market cases from claims data.

**Reporting rule.** Publish the misses. A framework with no published misses has not been tested.

### V2. Inter-rater reliability

**Method.** Two independent assessors score the same five organizations blind, without conferring. Compare control level scores and the composite.

**Cases or metric.** Correlation across control scores, plus the count of controls where the two answers differ by more than one verification tier or 20 coverage points.

**Reporting rule.** A correlation under 0.8 means the questions still carry too much interpretation and need further decomposition.

### V3. Predictive tracking

**Method.** Recruit twenty portfolio companies. Record baseline v2.0 scores, then track claims, downtime hours, and mean time to contain over 24 months.

**Cases or metric.** Correlation between baseline scenario minimum score and subsequent downtime hours. Note the confound: Coalition 2026 reports global severity already down 19 percent year over year, so any improvement must be measured against the market trend rather than against the baseline alone.

**Reporting rule.** Publish the result whichever way the result falls. State the confound in the publication.

[Back to the learning index](00-start-here.md)
