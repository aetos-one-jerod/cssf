---
title: "Project 8: Rehearse your response before you need one"
slug: 08-rehearse-your-response
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 8: Rehearse your response before you need one

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| PE2, UP5, GV4 | DA5, UP3 | S1, S2, S3, S5, S6 | PRJ-13, PRJ-07 |

## What you do

Run a practice session with leadership, legal, finance, and your IT provider, covering a ransomware attack with data theft, a wire fraud loss, and a key vendor outage. Sign agreements in advance with an incident response firm and a breach attorney. Decide your position on paying a ransom before an attack forces the question. Size your cyber insurance against a modeled loss, and confirm the policy starts paying before your expected recovery time ends.

## Why

Marsh McLennan ranked incident response planning and testing among the top five of 12 control groups, and found organizations running regular exercises performed better across the board. NetDiligence 2025 found insurance covered 69% of total incident cost for organizations under $2 billion in revenue, leaving the rest on your books.

## What your IT team calls this

Tabletop exercise, incident response retainer, and the business interruption waiting period in your cyber policy.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [PE2](../learn/areas/people.md#pe2) | Primary | Executives, legal, communications, IT, finance, and key vendors | 8 | Tier 2 |
| [UP5](../learn/areas/uptime.md#up5) | Primary | Crisis management, external response capability, and disclosure execution | 7 | Tier 2 |
| [GV4](../learn/areas/govern.md#gv4) | Primary | Cyber insurance, sublimits, waiting periods, contingent business interruption, and retainers | 7 | Tier 2 |
| [DA5](../learn/areas/data.md#da5) | Supporting | Data protection compliance and breach notification readiness | 5 | Tier 3 |
| [UP3](../learn/areas/uptime.md#up3) | Supporting | Manual workarounds and degraded-mode operating procedures | 7 | Tier 2 |

## Evidence to demand

- **PE2.** Tested plan, last tabletop date and participant list including executives and legal, scenario coverage against the Loss Scenarios tab, after action items with owners and closure dates.
- **UP5.** Signed retainers or panel arrangements with response times, named activation authority and threshold, ransom payment position approved in advance, holding statements drafted, out of band communication method tested, insurer notification requirements understood.
- **GV4.** Policy schedule with limits and sublimits, waiting period in hours against tested RTO, contingent and dependent business interruption wording, social engineering sublimit, named panel counsel and forensics retainer, ransom payment policy.

## Questions to ask your IT team or vendor

- Who has authority to isolate systems and declare an incident?
- Do retainers exist for incident response, forensics, and breach counsel?
- How many hours is the policy waiting period, and how does the period compare with our tested recovery time?
- What is our position on paying a ransom, and who decides?
- What modeled loss sets our policy limit, and when did the broker last review the limit?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Book the tabletop inside 60 days. Invite leadership, legal, finance, and your IT provider.
- [ ] Sign agreements with an incident response firm and a breach attorney.
- [ ] Decide your position on paying a ransom.
- [ ] Read the business interruption waiting period in your cyber policy.

**Days 31 to 60**

- [ ] Run the tabletop with three scenarios: ransomware with data theft, wire fraud, and a key vendor outage. Use the exercise kit.
- [ ] Record decisions, gaps, and owners.
- [ ] Compare the waiting period with your tested recovery time.
- [ ] Size the policy limit against a modeled loss for your weakest scenario, with your broker.

**Days 61 to 90**

- [ ] Close the gaps from the tabletop.
- [ ] Update the incident contact card.
- [ ] Schedule the next exercise inside 180 days.

## Done when

- The last tabletop ran inside 180 days.
- Retainers are signed.
- The waiting period is shorter than the tested recovery time, and the policy limit matches a modeled loss.

## Common pitfalls

- Holding the exercise with IT alone.
- Skipping legal and finance.
- Recording no decisions.
- Treating the exercise as a slide presentation.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-13: Incident Response Plan, Retainers, Notification Readiness, and Exercises

**Objective.** Execute incident response and recovery fast with pre-arranged help and tested plans.

**Scope.** Incident response and recovery plans with playbooks for ransomware with data theft, funds transfer fraud, and vendor outage. Retainers for IR, forensics, breach counsel, and communications. Ransom payment position decided in advance. Notification obligations and timelines. Executive and stakeholder tabletop exercises with vendors. Lessons learned into remediation.

**Key deliverables.**

- IR plan and playbooks
- Recovery plan
- IR, forensics, counsel, and PR retainers
- Ransom position memo
- Notification matrix
- Tabletop report with remediation items

**Success metrics.** Days since executive tabletop under 180. Exercise findings closed on schedule.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Named cyber executive (CSSF GV1) | Phase 2 | 4 to 7 | PRJ-11, PRJ-05 | 25K to 100K | $44,000 | $55,000 | $209,000 | 100 | Medium |

**Cost basis.** Plan, three playbooks, and recovery plan at 140 hours plus 20 hours of counsel. Retainer at $45,000 per year for a 4-hour SLA with tabletop and plan review included. Breach counsel and communications firms on panel at no standing fee.

**Ways to lower cost.** Choose a retainer with the annual tabletop and plan review included. Confirm the retainer carrier panel matches the cyber insurance policy.

### PRJ-07: Business Impact Analysis, Risk Appetite, and Risk Register (shared with another project)

**Objective.** Tier business processes by downtime tolerance and cost per day so security spend follows business impact.

**Scope.** Critical Processes inventory per CSSF. Business impact analysis with RTO and RPO per process. Risk appetite and tolerance statements. Standard risk scoring method. Risk register tied to ERM. Process to system, data, identity, and vendor dependency map. Insurance limits and BI waiting period checked against modelled loss.

**Key deliverables.**

- Critical Processes tab completed
- BIA with RTO and RPO per process
- Board-approved risk appetite statement
- Risk scoring method
- Risk register with treatment plans
- Dependency map
- Insurance adequacy memo

**Success metrics.** Critical asset gap under 5 points. Dependency map refreshed annually.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COO with named cyber executive | Phase 1 | 1 to 4 | PRJ-11 | 25K to 100K | $61,500 | $15,400 | $107,700 | 150 | Low |

**Cost basis.** Ten consultant hours per critical process workshop plus 126 hours for risk method, register, dependency map, and insurance memo. Run is a 25 percent annual refresh.

**Ways to lower cost.** Run the revenue-impact calculation once and reuse the result for BIA, risk register, and insurance sizing.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Control what your vendors reach](07-control-what-vendors-reach.md) | [All ten projects](README.md) | [Next: Test every app and portal you put online](09-test-every-app-and-portal.md)
