---
title: "CSSF sector overlay: operational technology"
slug: sector-overlay-ot
category: learn
tags:
  - cssf
  - operational-technology
  - manufacturing
last_reviewed: 2026-12-01
---


# Sector overlay: operational technology

Apply the overlay where production, process control, or building automation systems are present. These five controls replace PA3 rather than adding to PA3. Mid-market manufacturers carry their disruption exposure here, not in the corporate network.

When the overlay applies, mark PA3 not applicable in the workbook and report the OT total beside enterprise readiness. Do not blend the two. Blending hides the exposure the overlay exists to surface.

| Ref | Weight | Tier | Control question |
| --- | --- | --- | --- |
| OT1 | 9 | Tier 1 | Is the OT or production network separated from the corporate network by an enforced boundary, with no flat path from a compromised office endpoint to a control system? |
| OT2 | 9 | Tier 1 | Do you hold a current inventory of control systems, PLCs, HMIs, historians, and their firmware versions, including end of life status? |
| OT3 | 8 | Tier 2 | Is vendor and integrator remote access to control systems brokered, time bound, session recorded, and approved per session rather than standing? |
| OT4 | 8 | Tier 2 | Have you tested recovery of control systems and production data specifically, rather than assuming IT backups cover them? |
| OT5 | 7 | Tier 2 | Are safety instrumented systems isolated from both IT and OT networks, with changes controlled and physically verifiable? |

## OT1

**Business risk if absent.** A corporate ransomware event which reaches production stops revenue, not only email. DBIR 2026 records 3,627 manufacturing incidents, among the largest verticals in the dataset.

**Evidence to demand.** Boundary design and rule set, results of a segmentation validation test, documented data flows crossing the boundary, jump host or broker configuration.

## OT2

**Business risk if absent.** OT assets outlive IT assets by decades and sit outside standard discovery. Unknown control systems cannot be patched, isolated, or recovered.

**Evidence to demand.** OT asset register with firmware and support status, discovery method used, count of end of life devices, owner per asset.

## OT3

**Business risk if absent.** Integrator remote access is the most common OT entry path and is usually a permanent tunnel nobody owns.

**Evidence to demand.** Remote access broker configuration, list of standing OT tunnels, session recordings, per session approval records, vendor account authentication method.

## OT4

**Business risk if absent.** Control system recovery involves configuration, firmware, and licences which standard backup jobs miss. Discovering the gap during an outage adds days.

**Evidence to demand.** OT specific backup scope, last control system restore test date and measured duration, offline copies of engineering workstations and project files, licence and configuration escrow.

## OT5

**Business risk if absent.** Safety systems carry consequences beyond downtime. A cyber pathway into safety functions is a life safety issue and a regulatory one.

**Evidence to demand.** Safety system network isolation evidence, change control records, physical key or switch controls, functional safety assessment date.

Source: the Verizon DBIR 2026 records 3,627 manufacturing incidents, among the largest verticals in the dataset. NetDiligence 2025 notes manufacturing losses held at five-year lows, which reflects claim severity rather than absence of exposure.

[Back to the learning index](00-start-here.md)
