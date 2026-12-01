# GitHub settings for this repository

Set these after you publish the repository.

## Description

> The Common Sense Security Framework v2.0: 8 areas, 38 controls, a free workbook, an offline self-assessment, eight critical projects, and crosswalks to NIST CSF 2.0, ISO 27002, and CIS Controls. By Aetos One.

Website field: `https://aetosone.com`

## Topics

```
common-sense-security-framework
cssf
cybersecurity
cyber-resilience
security-framework
security-assessment
self-assessment
security-roadmap
ransomware
business-continuity
nist-csf
iso-27002
cis-controls
vciso
risk-management
cyber-insurance
third-party-risk
incident-response
cybersecurity-education
aetos-one
```

## Publish the self-assessment as a web page

1. Open Settings, then Pages.
2. Set Source to Deploy from a branch.
3. Select the main branch and the root folder. Save.
4. The tool loads at `https://aetos-one-jerod.github.io/cssf/`. The root `index.html` forwards visitors to the tool. The tool links to the workbook with the absolute URL in `data/site.json`. The repository URL is `https://github.com/aetos-one-jerod/cssf`.

## Social preview

Open Settings, then General, then Social preview. Upload `assets/social-preview.png`.

## Release

Create a release named `v2.0.0` from the CHANGELOG entry. Attach `tools/cssf-base-self-assessment.html` and `workbook/CSSF-v2_0.xlsx`.
