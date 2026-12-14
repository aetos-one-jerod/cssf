# Changelog

## 2.1.0 (2026-12-14)

Driven by the [ARTEX stress test](./learn/10-artex-stress-test.md): the first published run of validation test V1 against the December 1, 2026 release, a re-test of the draft revision, and a rule-based second-rater check. The control count stays at 38. The Tier 1 count rises from ten to twelve.

**Controls**

- Promoted NW5 to Tier 1, weight 9. NW5 now covers partner, customer, employee mobile, and pre-production portals, authorization testing, abuse controls on high-impact APIs, application scan reports, and authenticated testing coverage.
- Promoted ID3 to Tier 1, weight 9, and rewrote ID3 for machine identities: short-lived credentials, secret scanning, network limits on service principals, and alerts on app credential additions
- Extended ID1 to customer, partner, and broker logins
- Added a 48-hour window to DV2 for internet-facing flaws on the KEV list or with a public exploit
- Extended DV5 to the business's own build and deployment pipelines and to script integrity on customer-facing pages
- Added a reconciliation of EDR counts against network discovery to DV1 evidence
- Added outbound restriction for production servers, control-plane velocity alerts, and tamper-protected log storage to NW4
- Added backup and management SaaS apps as privileged identities to PA2
- Added automated containment, decoys, and minute-level response targets to UP1
- Removed the CSSF's own model from the NW5 weight basis. Every weight again rests on outside evidence.

**Scoring and scenarios**

- Added loss scenario S6, outside data theft through applications
- Added a scoring rule: a control with several required parts takes the coverage and verification tier of its weakest part

**Workbook**

- Renamed the workbook to `CSSF-v2_1.xlsx` and the Core and Full tabs to CSSF v2.1 Core and CSSF v2.1 Full, with every formula updated
- Updated weight basis, evidence, crosswalk text, and Remediation Plan tiers for the revised controls, and added nine sources
- Added V1 and V2 notes to the Validation Method tab
- Restored the verification tier dropdown on the Full tab as a standard data validation

**Critical projects**

- Expanded the critical projects from eight to ten after a review against v2.1. The original eight left GV3, ID3, and NW5 without a primary project, and DA3 with no project at all.
- Added Project 9, Test every app and portal you put online (NW5 primary), mapped to roadmap PRJ-03
- Added Project 10, Find your sensitive data and close extra access (DA3, ID3, and PE3 primary), mapped to roadmap PRJ-15 and PRJ-01
- Renamed Project 4 to Know what you own and what the internet sees, and made the master asset list (GV3) primary. Application testing moved to Project 9.
- Narrowed Project 1 to workforce logins. Customer, partner, and broker logins moved to Project 9, and service accounts, app keys, and the quarterly access review moved to Project 10.
- Made UP4 primary in Project 2, PA4 primary in Project 7, and GV4 primary in Project 8, with matching plan steps, and added messaging screening to Project 5 and master list reconciliation to Project 6
- Result: all twelve Tier 1 controls sit as a primary control in at least one project, and projects deliver 76 percent of total control weight as primary, up from 54 percent
- Added the asset master list, application register, and data and access review templates. Renamed the planner to `projects-planner.csv` and the graphic to `critical-projects.png`.

**Repository**

- Added steps to Projects 1, 3, 4, 6, and 7, and updated the Project 3 and roadmap PRJ-03 success metrics
- Added the stress test page and the validation folder with the models, both raters, and all ratings
- Version references now read v2.1. Notes about earlier releases name them by date or as version 2, so no current text reads as a 2.0 claim. The 2.0.0 entry below stays as the release record.
- NIST CSF 2.0, ISO/IEC 27002:2022, and CIS Controls v8.1 mappings are unchanged. Review the NW4, NW5, ID1, ID3, DV5, and UP1 mappings against the new scope before the next release.
- Open: the second-rater check on v2.1 scored kappa 0.64, below the 0.8 bar, mostly over how application scan reports score for injection flaws in NW5

## 2.0.0 (2026-12-01)

- Rebuilt the repository on CSSF v2.0: 8 areas and 38 controls
- Added the free workbook, the base self-assessment, loss scenarios, cadence and ownership, weights and validation, the OT overlay, and sources
- Added crosswalks to NIST CSF 2.0, ISO/IEC 27002:2022, and CIS Controls v8.1, with reverse indexes
- Added the eight critical projects with 30, 60, and 90 day plans, templates, and roadmap estimates
- Moved all content to CC BY 4.0
- Corrected the workbook crosswalk for UP1, replacing the withdrawn NIST subcategory RS.AN-01 with RS.MA-02
- Added the IBM Cost of a Data Breach Report 2026 to the workbook sources
- Rewrote text across the workbook and the repository to follow the Aetos One style rules
