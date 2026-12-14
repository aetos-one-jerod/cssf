# Data and access review checklist (Project 10)

## Find the sensitive data

- [ ] Run a discovery scan across file shares, email, cloud storage, and core SaaS applications
- [ ] Record where customer, employee, and financial records live, with an owner for each store
- [ ] Count folders open to every employee and public sharing links
- [ ] Count accounts able to export all data, and name the holder of each
- [ ] Label sensitive stores and confirm encryption on each

## Close extra access

- [ ] Remove access to sensitive folders open to everyone
- [ ] Remove public sharing links without a business reason
- [ ] Cut export rights to the people whose job requires them

## Joiners and leavers

- [ ] Match active accounts against the current staff and contractor list each quarter
- [ ] Disable every account without a current owner, in the directory and in each SaaS application
- [ ] End access on the last day for every departure, with HR and IT sign-off
- [ ] Verify the identity of remote hires, including checks on video interviews

## Service accounts and app keys

- [ ] List every service account, app key, OAuth app, and machine identity, with an owner and an expiry date
- [ ] Move high-value keys to short-lived credentials usable only from expected networks
- [ ] Alert when anyone adds a new app credential
- [ ] Remove dormant app connections

## AI tools

- [ ] List the AI tools in use, approved or not
- [ ] Set the company data each approved tool reaches
- [ ] Block unapproved tools and offer an approved option

## Quarterly access review

- [ ] Review user, privileged, service, and machine accounts
- [ ] Review vendor accounts and AI agent permissions
- [ ] Record each exception with an owner and an end date

## Evidence to keep

Discovery scan output, count of sensitive stores open to all employees, count of accounts able to export all data, count of enabled accounts without a current owner, time from departure to access removal, service account and key inventory with expiry dates, AI tool inventory with data scope, access review records.
