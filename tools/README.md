# Tools

## CSSF base self-assessment

`cssf-base-self-assessment.html` is one file. Download the file and open the file in any modern browser.

- 38 controls in 8 areas, answered Yes or No
- A base readiness score with the Tier 1 floor cap at 60
- Area scores and a Gaps to plan list, Tier 1 first
- For each gap: the technical question for IT, the evidence to demand, NIST, ISO, and CIS references, and the critical project closing the gap
- Exports: an HTML report, a gaps CSV, and print to PDF

### Privacy

The tool makes no network requests. Answers stay in memory in the browser tab and clear when you refresh or close the page. Export before you leave.

### Limits

The base score reflects Yes or No answers only. Score coverage, verification, and loss scenarios in the [workbook](../workbook/README.md).

### Rebuild

Edit the files in `data/` or `scripts/tool-template.html`, then run `python3 scripts/build.py`. Do not edit the HTML file by hand. The tool links to the workbook with an absolute URL built from `data/site.json`. Set `repo_url` and `branch` there to match the published repository, then rebuild.

[Back to the index](../README.md)
