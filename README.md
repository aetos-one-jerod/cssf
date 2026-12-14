<p align="center"><img src="./assets/hero-banner.png" alt="Common Sense Security Framework v2.1. Eight areas. 38 controls. Built to shorten and cheapen business disruption." width="100%"></p>

<p align="center">
<a href="./LICENSE"><img alt="License: CC BY 4.0" src="https://img.shields.io/badge/license-CC_BY_4.0-lightgrey.svg"></a>
<img alt="Version 2.1" src="https://img.shields.io/badge/CSSF-v2.1-101830">
<img alt="8 areas" src="https://img.shields.io/badge/areas-8-375984">
<img alt="38 controls" src="https://img.shields.io/badge/controls-38-375984">
<img alt="Last reviewed December 14, 2026" src="https://img.shields.io/badge/last_reviewed-2026--12--14-E6AC2F">
</p>

# Common Sense Security Framework (CSSF) v2.1

> An executive assessment of the controls which most reduce the duration and cost of a business disruption. Each control is a governance question you own, paired with the evidence to demand from IT or a vendor. A No, or an honest statement of not knowing, is the signal to act.

**Want a named security leader to own your roadmap? Schedule a 30-minute conversation at [aetosone.com](https://aetosone.com).** The CSSF is maintained and provided courtesy of [Aetos One](https://aetosone.com). Learn more at [commonsenseframework.org](https://commonsenseframework.org/).

---

## Start in five minutes

| If you want to | Open |
| --- | --- |
| Get a base score and a gap list in 15 minutes | [Base self-assessment](./tools/cssf-base-self-assessment.html). Download the file and open the file in any browser, or use the [hosted copy](https://aetos-one-jerod.github.io/cssf/) once GitHub Pages is on. The tool works offline. |
| Score coverage, verification, and loss scenarios | [Free CSSF workbook](./workbook/README.md) |
| Plan the work to close the gaps | [The ten critical projects](./projects/README.md) |
| Show a customer, insurer, or auditor where the CSSF lines up | [Crosswalks to NIST CSF 2.0, ISO 27002, and CIS Controls](./crosswalks/README.md) |
| Read the framework first | [Start here](./learn/00-start-here.md) |

## Why business disruption is the target

<img src="./assets/why-it-matters.png" alt="Five statistics: a global average breach cost of 4.99 million dollars, a United States average of 11.5 million dollars, 247 days to identify and contain a breach, 88.10 percent of ransomware deployed outside business hours, and 28 percent of affected organizations fully recovering data" width="100%">

IBM and Ponemon Institute report in the [Cost of a Data Breach Report 2026](https://www.ibm.com/reports/data-breach) a global average cost of USD 4.99 million, up 12 percent, and a record United States average of USD 11.5 million. Breaches took 247 days on average to identify and contain. The Sophos Active Adversary Report 2026 found 88.10 percent of ransomware deployed outside business hours. The Veeam Data Trust and Resilience Report 2026 found only 28 percent of organizations hit by loss or encryption fully recovered their data. Duration and recovery decide the cost, so the CSSF scores duration and recovery.

## Eight areas, 38 controls

<img src="./assets/eight-areas.png" alt="The eight CSSF areas with their 38 controls, colored by tier" width="100%">

| Area | Controls | Focus |
| --- | --- | --- |
| [Govern Your Risk](./learn/areas/govern.md) | GV1 to GV4 | Owner, business priorities, inventory, insurance |
| [Protect Your Identities](./learn/areas/identities.md) | ID1 to ID5 | Sign-in, privilege, accounts, identity logs, AI agents |
| [Protect Your Devices](./learn/areas/devices.md) | DV1 to DV5 | Detection, patching, hardening, end of life, change |
| [Protect Your Networks](./learn/areas/networks.md) | NW1 to NW5 | Exposure, email, segmentation, logs, applications |
| [Protect Your Data](./learn/areas/data.md) | DA1 to DA5 | Backups, encryption, discovery, payments, breach duties |
| [Protect Your People](./learn/areas/people.md) | PE1 to PE4 | Training, exercises, joiners and leavers, remote work |
| [Protect Your Partnerships](./learn/areas/partnerships.md) | PA1 to PA5 | Vendors, access, on-site, concentration, contracts |
| [Protect Your Uptime](./learn/areas/uptime.md) | UP1 to UP5 | Around-the-clock response, tested recovery, workarounds |

Version 2.1 follows a test of the December 1, 2026 release against ARTEX, the AI agent framework behind a wave of 2026 intrusions, and a re-test of the revision. Both runs published their misses. Read the [ARTEX stress test](./learn/10-artex-stress-test.md) for what changed and why.

Protect Your Uptime arrived with version 2, which named business disruption as the target. Earlier versions had no continuity, recovery validation, or out-of-hours response control.

## How the score works

<img src="./assets/scoring-model.png" alt="Control score equals risk weight times coverage times verification multiplier. A Tier 1 gap caps reported readiness at 60 percent." width="100%">

1. **Coverage replaces maturity.** Count the percent of assets, identities, processes, or vendors where the control operates. Unmeasured coverage scores zero.
2. **Verification scales the score.** Asserted scores 0.40. Independently validated scores 1.00.
3. **Floor rules cap readiness.** Twelve Tier 1 controls carry weight 9 or 10. A gap in any one caps reported readiness at 60 percent. A control with several required parts scores at its weakest part.
4. **Scenarios score at the weakest link.** Read the weakest scenario first.
5. **Readiness reports twice.** Report once across the enterprise and once across critical assets only.

Read [how to score](./learn/01-how-to-score.md) for the steps and a worked example.

## Six loss scenarios

<img src="./assets/loss-scenarios.png" alt="Six loss scenarios and the controls in each chain" width="100%">

[Loss scenarios](./learn/03-loss-scenarios.md) shows each chain stage by stage.

## Ten critical projects

<img src="./assets/critical-projects.png" alt="Ten critical projects with the CSSF controls and loss scenarios each one addresses" width="100%">

Name one executive owner. Then run the ten projects: lock down every login, recover from ransomware, fix the flaws attackers use, know what you own and what the internet sees, stop payment fraud, watch around the clock, control what vendors reach, rehearse the response, test every app and portal you put online, and find your sensitive data and close extra access. Together the ten projects deliver all twelve Tier 1 controls. Each [project page](./projects/README.md) has a 30, 60, and 90 day plan, questions for IT, templates, and planning estimates.

## Crosswalks

<img src="./assets/crosswalk-coverage.png" alt="CSSF coverage of NIST CSF 2.0 subcategories, ISO/IEC 27002:2022 controls, and CIS Controls v8.1 Safeguards" width="100%">

The [crosswalks](./crosswalks/README.md) map every control to NIST CSF 2.0, ISO/IEC 27002:2022, and CIS Controls v8.1, with reverse indexes and CSV files. Use the CSSF to focus effort, then graduate to the full framework.

## What the CSSF does not claim

Version 2.1 does not claim to reduce how often incidents occur. Weights are ordinal priorities, not effect sizes or probabilities. Insurance and telemetry findings are correlations, not proof of cause. The [validation method](./learn/06-weights-and-validation.md) lists three tests to falsify the framework.

## Repository map

```
learn/        Framework guide, one page per area, scenarios, cadence, weights, sources
tools/        Base self-assessment (one HTML file, works offline)
workbook/     The free CSSF v2.1 workbook (XLSX)
projects/     The ten critical projects, templates, and the 16-project roadmap
crosswalks/   CSSF to NIST CSF 2.0, ISO/IEC 27002:2022, and CIS Controls v8.1
templates/    Scoring worksheet, critical processes, indicators, board report
data/         Source data for every generated page
scripts/      Importers and the build script
validation/   Retrospective tests, starting with the December 2026 ARTEX stress test
assets/       Images and image sources
```

## Thank you

The research behind the CSSF drew on many annual security reports. [Awesome Annual Security Reports](https://github.com/jacobdjwilson/awesome-annual-security-reports) is a curated GitHub list gathering freely available reports in one place, which made them easy to find. Thank you to the maintainer, Jacob Wilson, and to every contributor.

## Sources

IBM and Ponemon Institute, [Cost of a Data Breach Report 2026](https://www.ibm.com/reports/data-breach). The full list, with the findings used from each report, sits in [sources](./learn/08-sources.md).

## License

All CSSF resources use [CC BY 4.0](./LICENSE). Share and adapt with credit to Aetos One. Embedded fonts keep their own licenses. See [NOTICE.md](./NOTICE.md).

Repository: [github.com/aetos-one-jerod/cssf](https://github.com/aetos-one-jerod/cssf). Published by Aetos One Cyber Ltd. Last reviewed December 14, 2026. [aetosone.com](https://aetosone.com)
