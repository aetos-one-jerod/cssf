---
title: "Project 1: Lock down every login"
slug: 01-lock-down-every-login
category: projects
tags:
  - cssf
  - security-roadmap
  - critical-projects
last_reviewed: 2026-12-14
---


# Project 1: Lock down every login

| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |
| --- | --- | --- | --- |
| ID1, ID2 | ID3, PE1, PA2 | S1, S2, S3, S4, S5, S6 | PRJ-01 |

## What you do

Require a sign-in method fake websites fail to steal, such as a physical security key or a passkey on a company phone. Remove permanent administrator rights from everyday accounts, and grant elevated access only for the task at hand. Require your help desk or IT provider to verify a caller's identity before resetting a password. Give the logins you offer customers, partners, and brokers MFA, lockout, and protection against automated guessing. Keep the digital keys linking your systems out of your code, short-lived, and usable only from expected places.

## Why

Most attacks today start with a stolen login, not broken software. Sophos found compromised logins behind 67% of the incidents investigated in 2025. Once inside, attackers took control of the system governing every account in a median of 3.4 hours. In 2026, an AI-driven attack on Shinhan Bank entered through a loan-broker login and exposed 25,729 people's records, and one stolen app key opened 173 Microsoft 365 tenants in the ConnectWise Cloud Backup compromise.

## What your IT team calls this

Phishing-resistant MFA (FIDO2 or passkeys) and privileged access management. Also customer identity protection and secrets management.

## CSSF controls this project closes

| Ref | Role | What the control covers | Weight | Tier |
| --- | --- | --- | --- | --- |
| [ID1](../learn/areas/identities.md#id1) | Primary | Remote, administrative, cloud, and SaaS sign in for every workforce identity, plus customer, partner, and broker logins | 9 | Tier 1 |
| [ID2](../learn/areas/identities.md#id2) | Primary | Standing privileges, local admin rights, and privileged accounts across endpoints and cloud | 9 | Tier 1 |
| [ID3](../learn/areas/identities.md#id3) | Supporting | User, service, and machine accounts, API keys, app secrets, and OAuth tokens | 9 | Tier 1 |
| [PE1](../learn/areas/people.md#pe1) | Supporting | All staff, contractors, on-site partners, and help desk and support functions | 8 | Tier 2 |
| [PA2](../learn/areas/partnerships.md#pa2) | Supporting | Vendor access to your systems, data, and accounts, including backup and management apps | 8 | Tier 2 |

## Evidence to demand

- **ID1.** Authentication method inventory, percent of admins and remote users on phishing-resistant methods, confirmation legacy authentication is disabled, count of exception accounts. Inventory of customer, partner, and broker login surfaces with MFA, lockout, and bot defense status, and the count of external login surfaces without them.
- **ID2.** Count of standing local and privileged admins, just-in-time elevation logs, tiered admin model for identity systems, break glass account controls.

## Questions to ask your IT team or vendor

- What percent of administrators and remote users sign in with a phishing-resistant method today?
- How many accounts hold standing administrator rights?
- Is legacy authentication off for every application?
- Who approves a help desk password or MFA reset, and how does the help desk verify the caller?
- How many exception accounts exist, and who owns each?
- Which logins do we offer customers, partners, or brokers, and which lack MFA or lockout?
- Where do app keys and secrets live, and would we know if one leaked to a public code site?

## 30, 60, and 90 day plan

**Days 1 to 30**

- [ ] Inventory sign-in methods by application. Count accounts on legacy authentication.
- [ ] Enroll every administrator in a security key or a passkey on a company phone.
- [ ] Write the help desk caller verification procedure and brief the help desk.
- [ ] Create two break-glass accounts. Store the credentials offline and alert on any use.

**Days 31 to 60**

- [ ] Extend phishing-resistant sign-in to remote access, email, finance, and HR applications.
- [ ] Remove standing admin rights from everyday accounts.
- [ ] Start just-in-time elevation for server and cloud administrators.
- [ ] List every customer, partner, and broker login. Add MFA, lockout, and bot defense to each.

**Days 61 to 90**

- [ ] Move the remaining cloud and SaaS applications to phishing-resistant sign-in.
- [ ] Disable legacy authentication.
- [ ] Run the first quarterly access review. Cover service accounts, machine identities, vendors, and AI agents.
- [ ] Record every exception with an owner and an end date.
- [ ] Scan code, images, and pipelines for exposed keys. Move high-value app keys to short-lived credentials limited to expected networks.

## Done when

- 100 percent of administrators use phishing-resistant sign-in.
- Standing privileged accounts trend to zero.
- Legacy authentication is off.
- The help desk verifies every caller before a reset.
- Every customer, partner, and broker login has MFA, lockout, and bot defense.

## Common pitfalls

- Counting any MFA as done. Text messages and push approvals fail against modern phishing.
- Leaving a weak fallback method for administrators.
- Exempting executives.
- Letting the help desk reset process bypass the strong sign-in.
- Protecting employee logins and forgetting the portals built for partners and customers.

## Roadmap planning estimate

Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.

### PRJ-01: Identity Security: Phishing-Resistant MFA, Privileged Access, and Access Reviews

**Objective.** Enforce phishing-resistant authentication everywhere and remove standing privileged access.

**Scope.** FIDO2 or certificate authentication for remote, admin, and all cloud and SaaS access. Legacy authentication disabled. Just-in-time privilege elevation and removal of standing local admin. Quarterly access reviews for users, service accounts, machine identities, vendors, and AI agents. API key and OAuth token rotation and expiry.

**Key deliverables.**

- Phishing-resistant MFA rollout
- Legacy auth disabled
- PAM with just-in-time elevation
- Quarterly access review cycle
- Vendor account governance
- Token and key rotation standard

**Success metrics.** Phishing-resistant enrollment at 100 percent of admins. Standing privileged accounts trending to zero.

| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Identity owner | Phase 1 | 2 to 10 | PRJ-06 | 100K to 500K | $121,800 | $21,700 | $186,900 | 260 | High |

**Cost basis.** Native Entra build on an existing Microsoft 365 E3 baseline. Entra ID P2 at $10 per user per month for 10 percent of users who hold privilege or vendor access. Hardware keys at $50 for admins and exception users. Labor at 260 hours plus 0.4 per employee.

**Ways to lower cost.** Use Entra native features and Windows Hello passkeys. Skip a third-party PAM vault until service accounts justify one.

Reference profile: 500 employees, 600 endpoints, 700 scanned assets, 100 monitored vendors, Microsoft 365 E3 baseline. Pricing date: 2026-11-19.

---

[Previous: Name an executive owner](00-name-an-executive-owner.md) | [All eight projects](README.md) | [Next: Recover from ransomware](02-recover-from-ransomware.md)
