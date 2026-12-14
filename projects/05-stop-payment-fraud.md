---
title: "Project 5: Stop payment fraud and executive impersonation"
slug: 05-stop-payment-fraud
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 5: Stop payment fraud and executive impersonation

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| DA4, NW2, PE1 | GV4, ID4, UP5 | S1, S2, S3, S4 | PRJ-08, PRJ-05 |

## What you do

Before anyone changes vendor bank details or sends a wire, confirm by phone using a number from your own records, never a number from the request. Require two approvers above a set dollar amount. Train finance and executive staff to spot fake voice and video calls posing as leaders or vendors. Configure company email to stop criminals from sending messages posing as your business, and screen links and files arriving by email, chat, and other messaging tools.

## Why

Coalition 2026 claims data ranks business email compromise and funds transfer fraud as the two most common cyber claims, at 31% and 27%. The average funds transfer fraud loss was $141,000. FBI IC3 recorded $3.05 billion in business email compromise losses in 2025, including over $30 million tied to AI voice cloning.

## What your IT team calls this

Out-of-band payment verification, dual authorization, and DMARC enforcement, an email setting blocking spoofed messages.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [DA4](../learn/areas/data.md#da4) | Primary | Wire transfers, payment instructions, and vendor bank detail changes | 6 | Tier 3 |
| [NW2](../learn/areas/networks.md#nw2) | Primary | Email gateway, business email, and message filtering | 6 | Tier 3 |
| [PE1](../learn/areas/people.md#pe1) | Primary | All staff, contractors, on-site partners, and help desk and support functions | 8 | Tier 2 |
| [GV4](../learn/areas/govern.md#gv4) | Supporting | Cyber insurance, sublimits, waiting periods, contingent business interruption, and retainers | 7 | Tier 2 |
| [ID4](../learn/areas/identities.md#id4) | Supporting | Identity provider, directory, and authentication logs | 7 | Tier 2 |
| [UP5](../learn/areas/uptime.md#up5) | Supporting | Crisis management, external response capability, and disclosure execution | 7 | Tier 2 |

## Evidence to demand

- **DA4.** Out-of-band verification policy naming an independent number source, dual authorization thresholds, vendor bank change verification process, finance team training records, count of attempted fraud caught by the process.
- **NW2.** DMARC policy at reject or quarantine, sandboxing coverage, blocked message reporting, coverage of Teams and Slack style channels, secure email gateway bypass rate.
- **PE1.** Training completion rates, phishing and vishing simulation click and report rates over time, help desk identity verification procedure and its exception rate, synthetic media awareness module completion for finance and executive-adjacent staff, reporting rate as the primary metric rather than click rate.

## Questions to ask your IT team or vendor

- Who changes vendor bank details, and how does the team verify each change?
- What dollar amount triggers two approvers?
- Is DMARC at none, quarantine, or reject?
- What limit does our policy carry for funds transfer fraud and social engineering?
- Do chat and messaging tools get the same link and file screening as email?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Write the payment verification procedure. Use the template in the planning folder.
- [ ] Freeze vendor bank detail changes until the callback step is in place.
- [ ] Read your policy. Find the funds transfer fraud and social engineering sublimits.

**Days 31 to 60**

- [ ] Set the dollar threshold for two approvers.
- [ ] Move DMARC from monitor to quarantine to reject.
- [ ] Train finance, assistants, and executives on voice and video impersonation.
- [ ] Turn on link and file screening for chat and other messaging tools, not only email.

**Days 61 to 90**

- [ ] Audit 12 months of bank detail changes against the procedure.
- [ ] Test the help desk and finance team with a simulated voice call.
- [ ] Track the report rate as the main training metric.

## Done when

- No bank detail change or wire proceeds without a callback.
- DMARC runs at enforcement.
- Staff report more than 40 percent of simulated attacks.

## Common pitfalls

- Calling the number in the request.
- Skipping the check for urgent executive requests.
- Letting one person act as both approvers.
- Leaving DMARC at monitor mode.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-08: Workforce Security, Social Engineering Defense, and Payment Fraud Controls

**Objective.** Cut the human and payment fraud attack path from hire to offboarding.

**Scope.** Role-based training across email, voice, and messaging including deepfake impersonation. Phishing and vishing simulations. Help desk identity verification. Hiring identity verification for remote roles. Joiner, mover, leaver controls. Out-of-band verification and dual authorization for payments and vendor bank changes.

**Key deliverables.**

- Training program with role tracks
- Simulation program
- Help desk verification script
- Hiring verification standard
- Leaver deprovisioning SLA
- Payment verification procedure

**Success metrics.** Phishing and vishing report rate above 40 percent. Leaver access removed within SLA.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HR lead with CFO | Phase 1 | 3 to 8 | PRJ-11 | 25K to 100K | $35,000 | $23,000 | $104,000 | 120 | Low |

**Cost basis.** Awareness platform with phishing and vishing simulation at $24 per user per year plus a $5,000 impersonation module. Procedures at 100 hours plus 0.08 per employee. Background check fees sit in HR operations and are excluded.

**Ways to lower cost.** Run phishing and vishing simulations from the same platform. Use the HR system for leaver triggers.

### PRJ-05: 24x7 Managed Detection and Response with Full EDR and Email Threat Protection (shared with another project)

**Objective.** Detect and contain attacks around the clock with EDR on every device and a contracted response time.

**Scope.** EDR on every workstation, laptop, server, and mobile device including BYOD used for work. 24x7 MDR with named responder and pre-delegated isolation authority. Contractual response SLA. Threat intelligence feed. Email authentication with SPF, DKIM, and DMARC at enforcement plus link and attachment sandboxing across email and collaboration tools.

**Key deliverables.**

- EDR at full coverage
- MDR contract with response SLA
- Pre-delegated isolation authority
- Incident declaration criteria
- DMARC at p=reject
- Email and collaboration sandboxing

**Success metrics.** EDR coverage at 100 percent. Mean time to detect under 24 hours. Mean time to contain under 4 hours. Quarterly out-of-hours escalation test inside SLA.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Security operations lead | Phase 1 | 1 to 4 | None | 25K to 100K | $37,000 | $118,800 | $393,400 | 120 | High |

**Cost basis.** Managed detection with bundled EDR at $14 per endpoint per month for 600 endpoints ($16 under 400, $11.50 over 800). Email protection at $3 per user per month. Onboarding at 40 hours plus 0.08 per endpoint, plus DMARC enforcement.

**Ways to lower cost.** Pick an MDR provider with a bundled agent, 90-day log retention, and a tabletop. Bundle email protection with the Microsoft license where available.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Know what you own and what the internet sees](04-know-what-the-internet-sees.md) | [All ten projects](README.md) | [Next: Watch for attacks around the clock](06-watch-around-the-clock.md)
