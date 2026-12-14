---
title: "CSSF v2.1 and ARTEX: stress test, revision, and re-test"
slug: artex-stress-test
category: learn
tags:
  - cssf
  - validation
  - agentic-ai
  - artex
last_reviewed: 2026-12-14
---


# CSSF v2.1 and ARTEX: stress test, revision, and re-test

The CSSF validation method asks for retrospective tests with the misses published. This page reports the first run against the December 1, 2026 release, the changes the test drove in v2.1, a re-test of the revision, and a second-rater check of the coverage scoring.

## Bottom line

- Full implementation of all 38 controls cut modeled ARTEX loss by about 75 percent against a typical mid-market starting point. The result held at base rates of 5, 20, and 50 percent.
- Meeting only the Tier 1 floor, as written before this revision, cut modeled loss by about 25 percent. ARTEX entered where the floor did not look: peripheral web applications, APIs, partner logins, and exposed cloud secrets.
- NW5 mapped to 15 of 55 observed ARTEX behaviors, more than any other control, yet sat at Tier 2 and in no loss scenario.
- A 24x7 human team with a 4-hour median contained the attacker first in 17 to 50 percent of modeled races. Automated containment won 94 to 99 percent.
- Version 2.1 raises the floor alone to an 82 percent modeled loss cut if every part of each control works as scored, and 66 percent if the newer parts run at 60 percent strength. Full v2.1 lands between 83 and 97 percent.

## What ARTEX is

ARTEX is an open-source, LLM-driven, multi-agent penetration testing framework. Microsoft has observed six named state and criminal actors using ARTEX, and notes ARTEX introduces no new technique and does not obfuscate by default ([Microsoft, November 25, 2026](https://microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse)). The change is speed and scale. The FBI described the threat in FLASH-20261113-001 on November 13, 2026.

| Case | What happened | Source |
| --- | --- | --- |
| South Korean financial sector, September to October 2026 | Personal data of about 67,000 people taken through SQL injection and authentication bypass in a loan-broker inquiry service, an employee mobile system, and a sales-support system. Core banking held. Detection took 15 to 68 hours. | [Zscaler](https://www.zscaler.com/kr/blogs/security-research/threat-actor-abuses-agentic-ai-pentesting-framework-target-south-korean), [Korea JoongAng Daily](https://www.koreajoongangdaily.com/business/from-banks-to-lenders-suspected-ai-hacks-expose-cracks-in-koreas-financial-defenses/12904281) |
| ConnectWise Cloud Backup, October 2026 | A password spray of 151,000 attempts failed. A stolen backup app secret then produced unauthorized sign-ins in 173 Microsoft 365 tenants, and the backup service went offline for about four days. | [Microsoft](https://microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse), [BleepingComputer](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/) |
| VAPOR PANDA, from October 17, 2026 | ARTEX aimed at 200+ organizations in 11 days, with post-exploitation confirmed at nine. | [CrowdStrike](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/) |
| Mandiant incident response cases | About 4 hours from first compromised account to deep access, 15 minutes in one case. Endpoint protection blocked lateral movement. | [Google Threat Intelligence Group and Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks) |

## Method

**Coverage test.** 55 ARTEX behaviors from the FBI FLASH and vendor reports were scored against the question and evidence of every control. Result before the revision: 14 fully covered, 38 partly covered, 3 not covered, 60 percent weighted coverage. Coverage was strongest on managed endpoints and weakest at the front door and the exit. One rater scored the test. A blind second rater remains open work.

**Loss model.** A FAIR-style Monte Carlo model with 200,000 iterations simulated five attack paths drawn from the cases, against four control profiles. Severity came from the NetDiligence 2025 Cyber Claims Study average incident cost by revenue band. Response times came from the Korean detection reports and the ReliaQuest Annual Threat Report 2025. Control effectiveness values are expert priors entered as ranges, because no public study measures control effect against agentic attacks. Read the rankings and relative reductions as the findings and the dollar figures as illustrative. The code sits in [validation/artex-2026](../validation/artex-2026/README.md).

## What changed in v2.1

| Control | Change | Why |
| --- | --- | --- |
| NW5 | Promoted to Tier 1, weight 9. Scope now names partner, customer, employee mobile, and pre-production portals. Evidence asks for application scan reports, authenticated testing coverage, authorization testing (IDOR, authentication bypass, missing API authentication), rate limits, records-per-session alerts, minimal response fields, and a secret scan of shipped JavaScript. | 15 of 55 behaviors relied on NW5, and scanners miss authorization flaws. |
| ID1 | Scope extends to customer, partner, and broker logins, which need MFA, lockout, and bot defense. Workforce sign-in stays phishing resistant. | The Shinhan entry point was a broker login outside workforce scope. |
| ID3 | Promoted to Tier 1, weight 9. Asks for short-lived credentials, secret scanning, network limits on service principals and app credentials, and alerts on app credential additions. | One stolen app secret opened 173 tenants. A GitHub secret became Key Vault access in five minutes. Old leaked keys opened a network in Greece ([Vectra](https://www.vectra.ai/blog/artex-in-real-attacks-three-campaigns-since-september)). |
| DV1 | Evidence adds a reconciliation of EDR counts against network discovery, including VPN gateways, appliances, container hosts, and older Linux servers. | ARTEX operators aim agents at hosts with no endpoint sensor. |
| DV2 | Internet-facing flaws on the KEV list or with a public exploit get a fix or virtual patch within 48 hours. | 88 percent of exploitation of public-exploit flaws came within 48 hours in the first half of 2026 ([CrowdStrike](https://www.crowdstrike.com/en-us/blog/crowdstrike-2026-threat-hunting-report/)). |
| DV5 | Extends to the business's own build and deployment pipelines and to script integrity on customer-facing pages. | An ARTEX-linked intrusion tampered with a deployment pipeline and planted a checkout skimmer ([Huntress via Let's Data Science](https://letsdatascience.com/news/huntress-links-artex-ai-framework-to-checkout-skimming-intru-a2be7e69)). |
| NW4 | Adds outbound restriction for production servers, alerts on bursts of cloud management and permission-testing calls, and tamper-protected log storage. | ARTEX sent command output to 491 rotating webhook URLs in one case, and logs were altered in another. |
| PA2 | Treats backup, remote management, and other SaaS apps with tenant-wide permissions as privileged identities and removes dormant consents. | The ConnectWise compromise ran through the backup app's own access. |
| UP1 | Asks for automated containment of high-confidence detections, decoy accounts and honeytokens, and a response time measured in minutes. | Human-paced response lost most modeled races. At DIVD, an alert fired at 15 minutes and a person first saw the alert seven hours later. |
| S6 | New loss scenario: outside data theft through applications. Chain: GV3, NW1, NW5, ID1, ID3, DA3, NW4, UP1, DA5. | No scenario covered the most common ARTEX outcome. |
| Scoring | A control with several required parts takes the coverage and verification tier of its weakest part. | Six controls now name several parts. |

The control count stays at 38. The Tier 1 count rises from ten to twelve. A later review of the critical projects against v2.1 expanded the list from eight to ten. Project 9 tests public applications and portals (NW5). Project 10 finds sensitive data and closes extra access (DA3, ID3, PE3). All twelve Tier 1 controls now sit as a primary control in at least one project. The NW5 weight basis cites only outside evidence. The model result lives on this page, not in the weight.

## Re-test of v2.1

The same analyst wrote the changes and the model, so the re-test used three safeguards: a dilution factor for compound controls, a line-by-line search for anything the revision removed, and incidents published after the revision's design inputs.

| Profile | Modeled loss cut vs typical, parts run as scored | Parts at 60 percent strength | Parts at 30 percent strength |
| --- | --- | --- | --- |
| December 1 release, floor | 24% | 24% | 24% |
| v2.1 floor | 82% | 66% | 48% |
| December 1 release, full | 76% | 76% | 76% |
| v2.1 full | 97% | 92% | 83% |

- The v2.1 full result at full strength reproduces the earlier addenda result by construction, so 83 to 92 percent is the defensible range.
- The ConnectWise-style vendor-app path falls from 23 percent under the December 1 release floor to 12 percent under the v2.1 floor, driven by ID3's promotion.
- A modeled pipeline tampering and skimming path falls from 3.1 percent under the full December 1 release to between 0.4 and 2.3 percent under v2.1 full, depending on how fully the new DV5 parts run.
- The first draft of the revision dropped application scan reports and authenticated testing coverage from NW5. Version 2.1 restores both.
- Eight behaviors from incidents published after the revision's first draft (the European Commission, DIVD, Huntress, Vectra, and Sophos reports) shaped the v2.1 corrections, so they no longer count as out-of-sample. No fresh out-of-sample test of v2.1 exists yet.

## Second-rater check

Validation test V2 calls for two raters. The second rater used a different method on purpose. Rater 1 judged each behavior against hand-picked controls. Rater 2 is a rule-based reader: for each behavior, a named defense and a general area were written as text patterns from vendor guidance, then searched across every control's question and evidence with no control mapping supplied. One pattern was corrected after the first run, where "delegation" matched "delegation of containment authority" in GV1. Every other rule ran as first written.

| Text scored | Behaviors | Agreement | Cohen's kappa | Weighted coverage, rater 1 | Weighted coverage, rater 2 |
| --- | --- | --- | --- | --- | --- |
| December 14 draft | 63 | 92% | 0.85 | 75% | 77% |
| v2.1 | 63 | 83% | 0.64 | 79% | 84% |

- On the draft, kappa cleared the 0.8 bar V2 sets.
- On v2.1, kappa fell to 0.64, below the bar. Seven of eleven disagreements turn on one question: do application scan reports, now back in NW5 evidence, count as full coverage for injection flaws such as SQL injection, XXE, and SSRF? Rater 2 says yes. Rater 1 says partial. Under V2's own rule, NW5 still carries too much interpretation.
- Rater 2 found one gap rater 1 missed: GV3 already requires reconciliation between discovery tooling and the inventory, which covers part of the unmanaged-device problem.
- Both raters share one author. The check tests the control text for consistency, not two independent judgments of real organizations, so V2 stays open.

## What the tests do not show

- The priors are judgment. A biased set would shift absolute dollars more than rankings.
- Public cases skew toward banks, ministries, and an MSP vendor. Mid-market victims rarely publish.
- No public ARTEX case has yet ended in encryption. A dark web post advertised an ARTEX fork with ransomware in late November 2026, with no code or samples. If a working ransomware stage appears, DA1 and UP2 regain weight against this threat.
- Some figures conflict across sources. KB Kookmin's exposure appears as 119 records in one report and 119,000 clients in another. ConnectWise tenant counts appear as 173 and 162. Neither conflict enters the model.

## What remains open

1. Decide how scan reports score for injection flaws in NW5, then rerun the second-rater check.
2. A V2 test with two people scoring real organizations blind.
3. Control-level outcome data from a claims carrier or incident response firm, to replace the priors.
4. A fresh out-of-sample test of v2.1 against incidents published after December 14, 2026.
5. A public estimate of how often a mid-market firm draws an ARTEX campaign in a year. The annualized loss depends on the answer.
6. A conflict disclosure: Aetos One sells managed detection and response, and the UP1 change raises the bar for the same service category.

[Back to the learning index](00-start-here.md)
