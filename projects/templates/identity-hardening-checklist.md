# Identity hardening checklist (Project 1)

## Phishing-resistant sign-in

- [ ] List every application and the sign-in method each one allows
- [ ] Count administrators and remote users on phishing-resistant methods (target: all administrators)
- [ ] Issue security keys or enroll passkeys on company phones
- [ ] Disable legacy authentication protocols
- [ ] Remove weak fallback methods for administrators
- [ ] Create two break-glass accounts, store credentials offline, alert on use

## Privilege

- [ ] List accounts with standing administrator rights
- [ ] Remove standing rights from everyday accounts
- [ ] Turn on just-in-time elevation for server and cloud administrators
- [ ] Record each exception with an owner and an end date

## Access review

The quarterly access review, service accounts, and app keys sit in Project 10. Use the [data and access review checklist](./data-and-access-review-checklist.md). Customer, partner, and broker logins sit in Project 9.

## Help desk

- [ ] Write the caller verification procedure
- [ ] Require a second verification step before any password or MFA reset
- [ ] Log every reset and review the exception rate monthly

## Evidence to keep

Authentication method inventory, percent of administrators and remote users on phishing-resistant methods, confirmation legacy authentication is off, count of exception accounts.
