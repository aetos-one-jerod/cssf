# Contributing

Thank you for helping improve the CSSF.

## What we accept

- Corrections to a control, a mapping, a source, or a figure
- Clearer wording for a question or an evidence item
- Better planning templates for the eight critical projects
- Translations
- Accessibility and usability fixes in the self-assessment tool

## What we do not merge

- Content which promotes a vendor or a product
- Statistics without a primary source
- Text copied from a paid or copyrighted standard
- New controls, weight changes, or tier changes without an issue and a discussion first

## How to submit

1. Fix a typo or a small error with a pull request.
2. Open an issue first for a new control, a changed weight, or a changed mapping. Describe the evidence.
3. Edit the files in `data/` or the templates in `scripts/`. Do not edit generated files by hand. Generated files are the area pages, the crosswalk files, the project pages, the templates CSV files, and the tool.
4. Run `python3 scripts/build.py` and commit the regenerated files with your change.
5. Open the pull request and fill in the checklist.

## Writing style

Use short sentences and active voice. Lead with the conclusion. Name the control, the evidence, or the number. Cite a primary source for every statistic. Use plain Markdown.

## License

By submitting a pull request, you agree to release your contribution under CC BY 4.0.
