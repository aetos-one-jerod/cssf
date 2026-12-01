---
title: "CSSF crosswalks"
slug: crosswalks
category: crosswalks
tags:
  - cssf
  - nist-csf
  - iso-27002
  - cis-controls
last_reviewed: 2026-12-01
---


# CSSF crosswalks

Use the crosswalks to show a customer, insurer, auditor, or board member where the CSSF lines up with the frameworks they know. A crosswalk shows overlap. A crosswalk is not an assessment against another framework.

![CSSF crosswalk coverage](../assets/crosswalk-coverage.png)

## Files

| File | What the file holds |
| --- | --- |
| [cssf-to-nist-csf-2-0.md](./cssf-to-nist-csf-2-0.md) | Every CSSF control mapped to NIST CSF 2.0 subcategories, plus a reverse index by function and category |
| [cssf-to-iso-27002-2022.md](./cssf-to-iso-27002-2022.md) | Every CSSF control mapped to ISO/IEC 27002:2022 controls, plus all 93 ISO controls with CSSF coverage |
| [cssf-to-cis-controls-v8-1.md](./cssf-to-cis-controls-v8-1.md) | Every CSSF control mapped to CIS Controls v8.1 Safeguards, plus all 153 Safeguards with CSSF coverage |
| [supplemental-references.md](./supplemental-references.md) | CISA CPG 2.0, cyber insurance underwriting controls, SEC 10-K risk categories, and FBI Winter SHIELD from the workbook |
| [cssf-crosswalk.csv](./cssf-crosswalk.csv) | Long format: one row for each CSSF control and framework reference (470 rows) |
| [cssf-crosswalk-matrix.csv](./cssf-crosswalk-matrix.csv) | Wide format: one row for each CSSF control with a column for each framework |
| [nist-csf-2.0-reverse-index.csv](./nist-csf-2.0-reverse-index.csv) | One row for each NIST CSF 2.0 subcategory with CSSF controls and roadmap projects, in the layout of the NIST CSF 2.0 CSSF roadmap |
| [iso-27002-2022-reverse-index.csv](./iso-27002-2022-reverse-index.csv) | One row for each ISO/IEC 27002:2022 control |
| [cis-controls-v8.1-reverse-index.csv](./cis-controls-v8.1-reverse-index.csv) | One row for each CIS Controls v8.1 Safeguard |

## Coverage at a glance

| Framework | Reference set | CSSF touches | Primary |
| --- | --- | --- | --- |
| NIST CSF 2.0 | 106 subcategories in 22 categories | 63 directly from the workbook crosswalk | Roadmap marks each subcategory Primary or Supporting |
| ISO/IEC 27002:2022 | 93 controls | 74 | 46 |
| CIS Controls v8.1 | 153 Safeguards | 125 | 66 |

## How the mappings work

**NIST CSF 2.0.** The workbook crosswalk lists the subcategories for each control. The type column comes from the NIST CSF 2.0 CSSF roadmap. Primary means a roadmap project whose primary controls include the CSSF control marks the subcategory Primary. Supporting means the project marks the subcategory Supporting. Workbook only means the workbook lists the pair and the roadmap does not.

**ISO/IEC 27002:2022 and CIS Controls v8.1.** Aetos One authored these mappings. Primary means the reference states the intent of the CSSF control. Supporting means the reference contributes to the control or supplies a building block. Where a framework has no matching reference, the mapping notes say so.

**Limits.** The mappings are directional. NIST, ISO, and CIS have not reviewed or endorsed them. ISO and CIS references list control titles only. Read each framework for the full text. Confirm each mapping against your own scope before you rely on the mapping for an audit or a contract.

**Coverage is not equivalence.** The CSSF has 38 controls. NIST CSF 2.0 has 106 subcategories, ISO/IEC 27002:2022 has 93 controls, and CIS Controls v8.1 has 153 Safeguards. The CSSF focuses on the controls which shorten and cheapen business disruption. Expect gaps in the reverse indexes. Use the CSSF to focus effort, then graduate to the full framework.

[Back to the index](../README.md)
