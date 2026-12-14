#!/usr/bin/env python3
"""Regenerate the generated content from the data folder.

Usage: python3 scripts/build.py
Needs Python 3.8 or later. No third-party packages.

Generated files: learn/areas, learn/03, learn/05 to learn/08, crosswalks, templates CSV files,
projects pages, and tools/cssf-base-self-assessment.html. Edit the data files or the
templates in scripts, then rerun. Do not edit generated files by hand.
"""
import base64, csv, io, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "cssf-v2.json").read_text(encoding="utf-8"))
NIST = json.loads((ROOT / "data" / "nist-csf-2.0.json").read_text(encoding="utf-8"))
ROAD = {p["id"]: p for p in json.loads((ROOT / "data" / "roadmap.json").read_text(encoding="utf-8"))["projects"]}
PROJ = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))["projects"]
SITE = json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8"))
NOTES = json.loads((ROOT / "data" / "area-notes.json").read_text(encoding="utf-8"))
META = D["meta"]
CTRL = {c["ref"]: c for c in D["controls"]}
AREA_BY_NAME = {a["name"]: a for a in D["areas"]}
ISO, CIS, CISC = D["iso_titles"], D["cis_safeguards"], D["cis_controls"]
FUNCS = ["Govern", "Identify", "Protect", "Detect", "Respond", "Recover"]
FUNC_OF = {"GV": "Govern", "ID": "Identify", "PR": "Protect", "DE": "Detect", "RS": "Respond", "RC": "Recover"}
THEMES = {"5": "Organizational controls", "6": "People controls", "7": "Physical controls", "8": "Technological controls"}
SCEN = {s["id"]: s for s in D["scenarios"]}
FM = f"last_reviewed: {META['last_reviewed']}"


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_csv(rel, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(buf.getvalue(), encoding="utf-8")


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def front(title, slug, category, tags):
    t = "\n".join(f"  - {x}" for x in tags)
    return f'---\ntitle: "{title}"\nslug: {slug}\ncategory: {category}\ntags:\n{t}\n{FM}\n---\n\n'


def nist_cat(sid):
    return sid.split("-")[0]


def iso_label(i):
    return f"{i} {ISO[i]}"


def cis_label(i):
    return f"{i} {CIS[i]}"


def nist_label(i):
    return f"{i} {NIST['subcategories'][i]['text']}"


# project lookups
PROJ_OF_CTRL = {}
for p in PROJ:
    for r in p["controls_primary"]:
        PROJ_OF_CTRL.setdefault(r, []).append((p["number"], "primary"))
    for r in p["controls_supporting"]:
        PROJ_OF_CTRL.setdefault(r, []).append((p["number"], "supporting"))
PROJ_BY_NUM = {p["number"]: p for p in PROJ}


def nist_type(ref, sid):
    """Primary or Supporting from the roadmap, else Workbook only."""
    for p in ROAD.values():
        sub = {x["id"]: x["mapping"] for x in p["subcategories"]}
        if sid in sub and ref in p["primary_controls"] and sub[sid] == "Primary":
            return "Primary"
    for p in ROAD.values():
        sub = {x["id"]: x["mapping"] for x in p["subcategories"]}
        if sid in sub and (ref in p["primary_controls"] or ref in p["supporting_controls"]):
            return "Supporting"
    return "Workbook only"


# ------------------------------------------------------------------ area pages
def area_page(a):
    L = [front(f"CSSF v2.1 area: {a['name']}", a["slug"], "learn/areas", ["cssf", "cybersecurity", "security-controls", a["slug"]])]
    L.append(f"# {a['name']} ({a['code']})\n")
    L.append(f"> {NOTES[a['slug']]}\n")
    L.append(f"This area holds {len(a['controls'])} controls. Each control pairs a business question for executives with a technical question for IT, and lists the evidence to demand.\n")
    L.append("| Ref | What the control covers | Weight | Tier | Loss scenarios |")
    L.append("| --- | --- | --- | --- | --- |")
    for ref in a["controls"]:
        c = CTRL[ref]
        L.append(f"| [{ref}](#{ref.lower()}) | {cell(c['scope'])} | {c['weight']} | {c['tier']} | {', '.join(c['scenarios']) or 'None'} |")
    L.append("")
    for ref in a["controls"]:
        c = CTRL[ref]
        L.append(f"## {ref}\n")
        L.append(f"**{c['scope']}**\n")
        L.append(f"**Business control question.** {c['business_question']}\n")
        L.append(f"**Technical control question.** {c['technical_question']}\n")
        projs = PROJ_OF_CTRL.get(ref, [])
        pl = ", ".join(f"[Project {n}](../../projects/{PROJ_BY_NUM[n]['slug']}.md) ({k})" for n, k in projs) or "None"
        L.append("| Weight | Tier | Default cost band | Loss scenarios | Critical projects |")
        L.append("| --- | --- | --- | --- | --- |")
        L.append(f"| {c['weight']} | {c['tier']} | {c['remediation_band']} | {', '.join(c['scenarios']) or 'None'} | {pl} |\n")
        L.append(f"**Business risk if absent.** {c['risk_if_absent']}\n")
        L.append(f"**Evidence to demand from IT or a vendor.** {c['evidence']}\n")
        L.append(f"**Weight basis.** {c['weight_basis']}\n")
        L.append("**Crosswalk**\n")
        L.append("| Framework | Reference | Type |")
        L.append("| --- | --- | --- |")
        for sid in c["nist"]:
            L.append(f"| NIST CSF 2.0 | {cell(nist_label(sid))} | {nist_type(ref, sid)} |")
        for i in c["iso"]["primary"]:
            L.append(f"| ISO/IEC 27002:2022 | {cell(iso_label(i))} | Primary |")
        for i in c["iso"]["supporting"]:
            L.append(f"| ISO/IEC 27002:2022 | {cell(iso_label(i))} | Supporting |")
        for i in c["cis"]["primary"]:
            L.append(f"| CIS Controls v8.1 | {cell(cis_label(i))} | Primary |")
        for i in c["cis"]["supporting"]:
            L.append(f"| CIS Controls v8.1 | {cell(cis_label(i))} | Supporting |")
        notes = [n for n in (c["iso"].get("note"), c["cis"].get("note")) if n]
        if notes:
            L.append("")
            L.append("Mapping notes: " + " ".join(notes))
        L.append("")
    L.append("---\n")
    L.append("[Back to the learning index](../00-start-here.md) | [Run the self-assessment](../../tools/cssf-base-self-assessment.html) | [Crosswalks](../../crosswalks/README.md)")
    return "\n".join(L)


# ------------------------------------------------------------------ crosswalks
def crosswalk_long():
    rows = []
    for c in D["controls"]:
        base = [c["ref"], c["area"], c["tier"], c["weight"]]
        for sid in c["nist"]:
            rows.append(base + ["NIST CSF", "2.0", sid, NIST["subcategories"][sid]["text"], nist_type(c["ref"], sid)])
        for i in c["iso"]["primary"]:
            rows.append(base + ["ISO/IEC 27002", "2022", i, ISO[i], "Primary"])
        for i in c["iso"]["supporting"]:
            rows.append(base + ["ISO/IEC 27002", "2022", i, ISO[i], "Supporting"])
        for i in c["cis"]["primary"]:
            rows.append(base + ["CIS CSC", "8.1", i, CIS[i], "Primary"])
        for i in c["cis"]["supporting"]:
            rows.append(base + ["CIS CSC", "8.1", i, CIS[i], "Supporting"])
    write_csv("crosswalks/cssf-crosswalk.csv",
              ["cssf_ref", "cssf_area", "cssf_tier", "cssf_weight", "framework", "framework_version", "reference_id", "reference_title", "mapping_type"], rows)
    return len(rows)


def crosswalk_matrix():
    rows = []
    for c in D["controls"]:
        rows.append([c["ref"], c["area"], c["scope"], c["weight"], c["tier"], ", ".join(c["nist"]),
                     ", ".join(c["iso"]["primary"]), ", ".join(c["iso"]["supporting"]),
                     ", ".join(c["cis"]["primary"]), ", ".join(c["cis"]["supporting"]),
                     c["cisa_cpg"], c["insurance_control"], c["ten_k_risks"], c["winter_shield"]])
    write_csv("crosswalks/cssf-crosswalk-matrix.csv",
              ["cssf_ref", "cssf_area", "cssf_scope", "cssf_weight", "cssf_tier", "nist_csf_2_0", "iso_27002_2022_primary", "iso_27002_2022_supporting",
               "cis_csc_8_1_primary", "cis_csc_8_1_supporting", "cisa_cpg_2_0", "cyber_insurance_control", "sec_10k_risk_categories", "fbi_winter_shield_supporting"], rows)


def nist_reverse():
    direct = {}
    for c in D["controls"]:
        for sid in c["nist"]:
            direct.setdefault(sid, []).append(c["ref"])
    road = {}
    for p in ROAD.values():
        for s in p["subcategories"]:
            road.setdefault(s["id"], []).append((p["id"], s["mapping"], p["primary_controls"]))
    crit_by_prj = {}
    for pr in PROJ:
        for rid in pr["roadmap"]:
            crit_by_prj.setdefault(rid, []).append(pr["number"])
    ids = sorted(set(direct) | set(road), key=lambda s: (FUNCS.index(FUNC_OF[s[:2]]), s))
    rows = []
    for sid in ids:
        sc = NIST["subcategories"][sid]
        cat = NIST["categories"][sc["category"]]
        rp = road.get(sid, [])
        prim = sorted({r[0] for r in rp if r[1] == "Primary"})
        supp = sorted({r[0] for r in rp if r[1] == "Supporting"})
        via = sorted({x for r in rp if r[1] == "Primary" for x in r[2]})
        crit = sorted({n for r in rp for n in crit_by_prj.get(r[0], [])})
        rows.append([sc["function"], sc["category"], cat["name"], sid, sc["text"], ", ".join(sorted(direct.get(sid, []))),
                     ", ".join(via), ", ".join(prim), ", ".join(supp), ", ".join(str(n) for n in crit)])
    write_csv("crosswalks/nist-csf-2.0-reverse-index.csv",
              ["csf_function", "csf_category_id", "csf_category_name", "csf_subcategory_id", "csf_subcategory_text", "cssf_controls_workbook_crosswalk",
               "cssf_controls_via_roadmap_primary", "roadmap_projects_primary", "roadmap_projects_supporting", "critical_projects"], rows)
    return rows


def iso_reverse():
    prim, supp = {}, {}
    for c in D["controls"]:
        for i in c["iso"]["primary"]:
            prim.setdefault(i, []).append(c["ref"])
        for i in c["iso"]["supporting"]:
            supp.setdefault(i, []).append(c["ref"])
    keys = sorted(ISO, key=lambda k: tuple(int(x) for x in k.split(".")))
    rows = []
    for i in keys:
        cov = "Primary" if i in prim else ("Supporting" if i in supp else "Not mapped")
        rows.append([THEMES[i.split(".")[0]], i, ISO[i], ", ".join(sorted(prim.get(i, []))), ", ".join(sorted(supp.get(i, []))), cov])
    write_csv("crosswalks/iso-27002-2022-reverse-index.csv", ["theme", "iso_control_id", "iso_control_title", "cssf_primary", "cssf_supporting", "coverage"], rows)
    return rows


def cis_reverse():
    prim, supp = {}, {}
    for c in D["controls"]:
        for i in c["cis"]["primary"]:
            prim.setdefault(i, []).append(c["ref"])
        for i in c["cis"]["supporting"]:
            supp.setdefault(i, []).append(c["ref"])
    keys = sorted(CIS, key=lambda k: tuple(int(x) for x in k.split(".")))
    rows = []
    for i in keys:
        cov = "Primary" if i in prim else ("Supporting" if i in supp else "Not mapped")
        rows.append([i.split(".")[0], CISC[i.split(".")[0]], i, CIS[i], ", ".join(sorted(prim.get(i, []))), ", ".join(sorted(supp.get(i, []))), cov])
    write_csv("crosswalks/cis-controls-v8.1-reverse-index.csv", ["cis_control", "cis_control_name", "safeguard_id", "safeguard_title", "cssf_primary", "cssf_supporting", "coverage"], rows)
    return rows


def crosswalk_pages(n_long, nist_rows, iso_rows, cis_rows):
    nist_cov = len(nist_rows)
    iso_cov = sum(1 for r in iso_rows if r[5] != "Not mapped")
    iso_prim = sum(1 for r in iso_rows if r[5] == "Primary")
    cis_cov = sum(1 for r in cis_rows if r[6] != "Not mapped")
    cis_prim = sum(1 for r in cis_rows if r[6] == "Primary")
    direct_ids = {s for c in D["controls"] for s in c["nist"]}
    # README
    L = [front("CSSF crosswalks", "crosswalks", "crosswalks", ["cssf", "nist-csf", "iso-27002", "cis-controls"])]
    L.append("# CSSF crosswalks\n")
    L.append("Use the crosswalks to show a customer, insurer, auditor, or board member where the CSSF lines up with the frameworks they know. A crosswalk shows overlap. A crosswalk is not an assessment against another framework.\n")
    L.append("![CSSF crosswalk coverage](../assets/crosswalk-coverage.png)\n")
    L.append("## Files\n")
    L.append("| File | What the file holds |")
    L.append("| --- | --- |")
    L.append("| [cssf-to-nist-csf-2-0.md](./cssf-to-nist-csf-2-0.md) | Every CSSF control mapped to NIST CSF 2.0 subcategories, plus a reverse index by function and category |")
    L.append("| [cssf-to-iso-27002-2022.md](./cssf-to-iso-27002-2022.md) | Every CSSF control mapped to ISO/IEC 27002:2022 controls, plus all 93 ISO controls with CSSF coverage |")
    L.append("| [cssf-to-cis-controls-v8-1.md](./cssf-to-cis-controls-v8-1.md) | Every CSSF control mapped to CIS Controls v8.1 Safeguards, plus all 153 Safeguards with CSSF coverage |")
    L.append("| [supplemental-references.md](./supplemental-references.md) | CISA CPG 2.0, cyber insurance underwriting controls, SEC 10-K risk categories, and FBI Winter SHIELD from the workbook |")
    L.append(f"| [cssf-crosswalk.csv](./cssf-crosswalk.csv) | Long format: one row for each CSSF control and framework reference ({n_long} rows) |")
    L.append("| [cssf-crosswalk-matrix.csv](./cssf-crosswalk-matrix.csv) | Wide format: one row for each CSSF control with a column for each framework |")
    L.append("| [nist-csf-2.0-reverse-index.csv](./nist-csf-2.0-reverse-index.csv) | One row for each NIST CSF 2.0 subcategory with CSSF controls and roadmap projects, in the layout of the NIST CSF 2.0 CSSF roadmap |")
    L.append("| [iso-27002-2022-reverse-index.csv](./iso-27002-2022-reverse-index.csv) | One row for each ISO/IEC 27002:2022 control |")
    L.append("| [cis-controls-v8.1-reverse-index.csv](./cis-controls-v8.1-reverse-index.csv) | One row for each CIS Controls v8.1 Safeguard |")
    L.append("")
    L.append("## Coverage at a glance\n")
    L.append("| Framework | Reference set | CSSF touches | Primary |")
    L.append("| --- | --- | --- | --- |")
    L.append(f"| NIST CSF 2.0 | {nist_cov} subcategories in 22 categories | {len(direct_ids)} directly from the workbook crosswalk | Roadmap marks each subcategory Primary or Supporting |")
    L.append(f"| ISO/IEC 27002:2022 | 93 controls | {iso_cov} | {iso_prim} |")
    L.append(f"| CIS Controls v8.1 | 153 Safeguards | {cis_cov} | {cis_prim} |")
    L.append("")
    L.append("## How the mappings work\n")
    L.append("**NIST CSF 2.0.** The workbook crosswalk lists the subcategories for each control. The type column comes from the NIST CSF 2.0 CSSF roadmap. Primary means a roadmap project whose primary controls include the CSSF control marks the subcategory Primary. Supporting means the project marks the subcategory Supporting. Workbook only means the workbook lists the pair and the roadmap does not.\n")
    L.append("**ISO/IEC 27002:2022 and CIS Controls v8.1.** Aetos One authored these mappings. Primary means the reference states the intent of the CSSF control. Supporting means the reference contributes to the control or supplies a building block. Where a framework has no matching reference, the mapping notes say so.\n")
    L.append("**Limits.** The mappings are directional. NIST, ISO, and CIS have not reviewed or endorsed them. ISO and CIS references list control titles only. Read each framework for the full text. Confirm each mapping against your own scope before you rely on the mapping for an audit or a contract.\n")
    L.append("**Coverage is not equivalence.** The CSSF has 38 controls. NIST CSF 2.0 has 106 subcategories, ISO/IEC 27002:2022 has 93 controls, and CIS Controls v8.1 has 153 Safeguards. The CSSF focuses on the controls which shorten and cheapen business disruption. Expect gaps in the reverse indexes. Use the CSSF to focus effort, then graduate to the full framework.\n")
    L.append("[Back to the index](../README.md)")
    write("crosswalks/README.md", "\n".join(L))

    # NIST page
    L = [front("CSSF to NIST CSF 2.0 crosswalk", "cssf-to-nist-csf-2-0", "crosswalks", ["cssf", "nist-csf"])]
    L.append("# CSSF to NIST CSF 2.0\n")
    L.append("NIST Cybersecurity Framework 2.0 organizes outcomes into six functions: Govern, Identify, Protect, Detect, Respond, and Recover. The tables map each CSSF control to subcategories, then list each subcategory with the CSSF controls touching the subcategory.\n")
    L.append("## CSSF controls to subcategories\n")
    for a in D["areas"]:
        L.append(f"### {a['name']}\n")
        L.append("| CSSF | Subcategory | Type |")
        L.append("| --- | --- | --- |")
        for ref in a["controls"]:
            c = CTRL[ref]
            for k, sid in enumerate(c["nist"]):
                L.append(f"| {ref if k == 0 else ''} | {cell(nist_label(sid))} | {nist_type(ref, sid)} |")
        L.append("")
    L.append("## Reverse index by function and category\n")
    L.append("Rows come from the workbook crosswalk and the NIST CSF 2.0 CSSF roadmap. A blank CSSF column means the roadmap uses the subcategory and the workbook crosswalk does not.\n")
    for fn in FUNCS:
        rs = [r for r in nist_rows if r[0] == fn]
        L.append(f"### {fn}\n")
        L.append("| Category | Subcategory | CSSF controls | Roadmap projects |")
        L.append("| --- | --- | --- | --- |")
        for r in rs:
            rp = ", ".join(x for x in [r[7] and f"{r[7]} (primary)", r[8] and f"{r[8]} (supporting)"] if x)
            L.append(f"| {r[1]} | {cell(r[3] + ' ' + r[4])} | {r[5] or ''} | {cell(rp)} |")
        L.append("")
    L.append("[Back to crosswalks](README.md)")
    write("crosswalks/cssf-to-nist-csf-2-0.md", "\n".join(L))

    # ISO page
    L = [front("CSSF to ISO/IEC 27002:2022 crosswalk", "cssf-to-iso-27002-2022", "crosswalks", ["cssf", "iso-27002", "iso-27001"])]
    L.append("# CSSF to ISO/IEC 27002:2022\n")
    L.append("ISO/IEC 27002:2022 holds 93 controls in four themes: organizational, people, physical, and technological. The tables map each CSSF control to ISO controls, then list all 93 ISO controls with the CSSF controls touching each one.\n")
    L.append("## CSSF controls to ISO controls\n")
    for a in D["areas"]:
        L.append(f"### {a['name']}\n")
        L.append("| CSSF | Primary | Supporting |")
        L.append("| --- | --- | --- |")
        for ref in a["controls"]:
            c = CTRL[ref]
            pr = "<br>".join(cell(iso_label(i)) for i in c["iso"]["primary"]) or "None"
            su = "<br>".join(cell(iso_label(i)) for i in c["iso"]["supporting"]) or "None"
            L.append(f"| {ref} | {pr} | {su} |")
        L.append("")
        notes = [f"{ref}: {CTRL[ref]['iso']['note']}" for ref in a["controls"] if CTRL[ref]["iso"].get("note")]
        for n in notes:
            L.append(f"- {n}")
        if notes:
            L.append("")
    L.append("## ISO controls to CSSF controls\n")
    for th in THEMES.values():
        rs = [r for r in iso_rows if r[0] == th]
        L.append(f"### {th}\n")
        L.append("| ISO control | CSSF primary | CSSF supporting |")
        L.append("| --- | --- | --- |")
        for r in rs:
            L.append(f"| {cell(r[1] + ' ' + r[2])} | {r[3] or 'None'} | {r[4] or 'None'} |")
        L.append("")
    L.append("[Back to crosswalks](README.md)")
    write("crosswalks/cssf-to-iso-27002-2022.md", "\n".join(L))

    # CIS page
    L = [front("CSSF to CIS Controls v8.1 crosswalk", "cssf-to-cis-controls-v8-1", "crosswalks", ["cssf", "cis-controls"])]
    L.append("# CSSF to CIS Controls v8.1\n")
    L.append("CIS Critical Security Controls v8.1 hold 18 Controls and 153 Safeguards. The tables map each CSSF control to Safeguards, then list all 153 Safeguards with the CSSF controls touching each one. Read the CIS document for Safeguard text and Implementation Group assignments.\n")
    L.append("## CSSF controls to Safeguards\n")
    for a in D["areas"]:
        L.append(f"### {a['name']}\n")
        L.append("| CSSF | Primary | Supporting |")
        L.append("| --- | --- | --- |")
        for ref in a["controls"]:
            c = CTRL[ref]
            pr = "<br>".join(cell(cis_label(i)) for i in c["cis"]["primary"]) or "None"
            su = "<br>".join(cell(cis_label(i)) for i in c["cis"]["supporting"]) or "None"
            L.append(f"| {ref} | {pr} | {su} |")
        L.append("")
        notes = [f"{ref}: {CTRL[ref]['cis']['note']}" for ref in a["controls"] if CTRL[ref]["cis"].get("note")]
        for n in notes:
            L.append(f"- {n}")
        if notes:
            L.append("")
    L.append("## Safeguards to CSSF controls\n")
    for k, name in CISC.items():
        rs = [r for r in cis_rows if r[0] == k]
        got = sum(1 for r in rs if r[6] != "Not mapped")
        L.append(f"### CIS Control {k}: {name}\n")
        L.append(f"CSSF touches {got} of {len(rs)} Safeguards.\n")
        L.append("| Safeguard | CSSF primary | CSSF supporting |")
        L.append("| --- | --- | --- |")
        for r in rs:
            L.append(f"| {cell(r[2] + ' ' + r[3])} | {r[4] or 'None'} | {r[5] or 'None'} |")
        L.append("")
    L.append("[Back to crosswalks](README.md)")
    write("crosswalks/cssf-to-cis-controls-v8-1.md", "\n".join(L))

    # supplemental
    L = [front("CSSF supplemental references", "supplemental-references", "crosswalks", ["cssf", "cisa-cpg", "cyber-insurance"])]
    L.append("# Supplemental references\n")
    L.append("The workbook crosswalk also maps each control to CISA Cross-Sector Cybersecurity Performance Goals 2.0, the control insurers ask about, and the SEC Form 10-K risk categories the control touches. The workbook retains FBI Operation Winter SHIELD as a supporting reference only.\n")
    L.append("CISA CPG 2.0 references are directional. Confirm each against the current CPG release before you publish or rely on the mapping. Winter SHIELD was a voluntary campaign with no published effect data, so no weight depends on Winter SHIELD.\n")
    L.append("| CSSF | CISA CPG 2.0 | Cyber insurance control | SEC 10-K risk categories | FBI Winter SHIELD (supporting) |")
    L.append("| --- | --- | --- | --- | --- |")
    for c in D["controls"]:
        L.append(f"| {c['ref']} | {cell(c['cisa_cpg'])} | {cell(c['insurance_control'])} | {cell(c['ten_k_risks'])} | {cell(c['winter_shield'])} |")
    L.append("\n[Back to crosswalks](README.md)")
    write("crosswalks/supplemental-references.md", "\n".join(L))


# ------------------------------------------------------------------ templates
def templates():
    write_csv("templates/scoring-worksheet.csv",
              ["ref", "area", "scope", "weight", "tier", "implemented_yes_no", "coverage_enterprise_pct", "coverage_critical_assets_pct", "verification_tier", "maturity_1_to_5_reported_only", "evidence_location", "notes"],
              [[c["ref"], c["area"], c["scope"], c["weight"], c["tier"], "", "", "", "", "", "", ""] for c in D["controls"]])
    write_csv("templates/critical-processes.csv", ["business_process", "process_owner", "revenue_or_cost_at_risk_per_day_usd", "max_tolerable_downtime_hours",
              "demonstrated_rto_hours_tested", "gap_hours", "supporting_systems", "critical_vendors", "single_point_of_failure_y_n", "manual_workaround_exists_y_n", "last_workaround_exercise", "estimated_cost_of_5_day_outage_usd"], [])
    write_csv("templates/leading-indicators.csv", ["indicator", "control", "how_measured", "frequency", "target", "owner_role", "owner_name", "current_value", "trend"],
              [[i["indicator"], i["control"], i["measure"], i["frequency"], i["target"], i["owner"], "", "", ""] for i in D["cadence"]["indicators"]])
    write_csv("templates/remediation-plan.csv", ["ref", "area", "scope", "tier", "default_cost_band", "headroom_points", "quote_implementation_usd", "annual_run_cost_usd", "owner", "due_date", "status"],
              [[c["ref"], c["area"], c["scope"], c["tier"], c["remediation_band"], "", "", "", "", "", ""] for c in D["controls"]])
    write_csv("templates/tier1-monthly-check.csv", ["ref", "scope", "implemented_yes_no", "coverage_enterprise_pct", "verification_tier", "floor_rule_status_pass_fail", "date_checked", "owner"],
              [[c["ref"], c["scope"], "", "", "", "", "", ""] for c in D["controls"] if c["tier"] == "Tier 1"])


# ------------------------------------------------------------------ learn pages generated from the workbook
def learn_pages():
    # scenarios
    L = [front("CSSF loss scenarios", "loss-scenarios", "learn", ["cssf", "loss-scenarios", "risk"])]
    L.append("# Loss scenarios: weakest-link scoring\n")
    nw = {5: "five", 6: "six", 7: "seven"}.get(len(D["scenarios"]), str(len(D["scenarios"])))
    L.append(f"A chain is only as closed as its worst control. The CSSF scores each scenario at its minimum, never at its average or its sum. These {nw} scores are the operational read on your exposure.\n")
    L.append("![Five CSSF loss scenarios and their chains](../assets/loss-scenarios.png)\n")
    L.append("Read the weakest scenario first, then the critical asset gap, then reported readiness. A composite above 80 percent with a scenario score below 40 percent means you have one open path and a comfortable average.\n")
    for s in D["scenarios"]:
        L.append(f"## {s['id']}. {s['name']}\n")
        L.append(f"{s['note']}\n")
        L.append("| Chain stage | Control | Weight | Tier | What the control covers |")
        L.append("| --- | --- | --- | --- | --- |")
        for st in s["chain"]:
            c = CTRL[st["ref"]]
            L.append(f"| {cell(st['stage'])} | {st['ref']} | {c['weight']} | {c['tier']} | {cell(c['scope'])} |")
        L.append("")
    L.append("[Back to the learning index](00-start-here.md)")
    write("learn/03-loss-scenarios.md", "\n".join(L))

    # cadence
    L = [front("CSSF cadence and ownership", "cadence-and-ownership", "learn", ["cssf", "metrics", "governance"])]
    L.append("# Cadence and ownership\n")
    L.append("A static annual questionnaire is a lagging indicator by design. The indicators below refresh between assessments, and each indicator has an owner.\n")
    L.append("## Assessment cadence\n")
    L.append("| Activity | Frequency | Scope |")
    L.append("| --- | --- | --- |")
    for a in D["cadence"]["activities"]:
        L.append(f"| {a['activity']} | {a['frequency']} | {cell(a['scope'])} |")
    L.append("\n## Leading indicators\n")
    L.append("| Indicator | Control | How measured | Frequency | Target | Owner |")
    L.append("| --- | --- | --- | --- | --- | --- |")
    for i in D["cadence"]["indicators"]:
        L.append(f"| {i['indicator']} | {i['control']} | {cell(i['measure'])} | {i['frequency']} | {i['target']} | {i['owner']} |")
    L.append("")
    L.append("The framework owner is the named GV1 executive. Indicator owners are accountable for the number, not for the outcome. If an indicator has no owner, delete the indicator rather than carrying the indicator unfilled.\n")
    L.append("Report each trend as improving, flat, or worsening. Three consecutive flat quarters on a Tier 1 indicator is a funding conversation, not a status update.\n")
    L.append("Track the indicators with the [leading indicators template](../templates/leading-indicators.csv). Report to the board or sponsor with the [board report template](../templates/board-report.md).\n")
    L.append("[Back to the learning index](00-start-here.md)")
    write("learn/05-cadence-and-ownership.md", "\n".join(L))

    # weights and validation
    L = [front("CSSF weights and validation", "weights-and-validation", "learn", ["cssf", "methodology", "validation"])]
    L.append("# Weights and validation\n")
    L.append("Every weight traces to a document. Weights are ordinal priorities derived from measured prevalence, measured duration effects, and claims severity. They are correlational. They are not causal.\n")
    L.append("## How the weights work\n")
    L.append("| Topic | Note |")
    L.append("| --- | --- |")
    for w in D["weight_notes"]:
        L.append(f"| {w['topic']} | {cell(w['text'])} |")
    L.append("\n## Weights by control\n")
    L.append("| Ref | Tier | Weight | Source behind the weight |")
    L.append("| --- | --- | --- | --- |")
    for c in D["controls"]:
        L.append(f"| {c['ref']} | {c['tier']} | {c['weight']} | {cell(c['weight_basis'])} |")
    L.append("\n## Validation method\n")
    L.append("Earlier versions made an effectiveness claim with no test attached. These three tests would falsify the framework.\n")
    for v in D["validation"]:
        L.append(f"### {v['test']}\n")
        L.append(f"**Method.** {v['method']}\n")
        L.append(f"**Cases or metric.** {v['metric']}\n")
        L.append(f"**Reporting rule.** {v['reporting_rule']}\n")
    L.append("[Back to the learning index](00-start-here.md)")
    write("learn/06-weights-and-validation.md", "\n".join(L))

    # OT overlay
    L = [front("CSSF sector overlay: operational technology", "sector-overlay-ot", "learn", ["cssf", "operational-technology", "manufacturing"])]
    L.append("# Sector overlay: operational technology\n")
    L.append("Apply the overlay where production, process control, or building automation systems are present. These five controls replace PA3 rather than adding to PA3. Mid-market manufacturers carry their disruption exposure here, not in the corporate network.\n")
    L.append("When the overlay applies, mark PA3 not applicable in the workbook and report the OT total beside enterprise readiness. Do not blend the two. Blending hides the exposure the overlay exists to surface.\n")
    L.append("| Ref | Weight | Tier | Control question |")
    L.append("| --- | --- | --- | --- |")
    for o in D["ot_overlay"]:
        L.append(f"| {o['ref']} | {o['weight']} | {o['tier']} | {cell(o['question'])} |")
    L.append("")
    for o in D["ot_overlay"]:
        L.append(f"## {o['ref']}\n")
        L.append(f"**Business risk if absent.** {o['risk_if_absent']}\n")
        L.append(f"**Evidence to demand.** {o['evidence']}\n")
    L.append("Source: the Verizon DBIR 2026 records 3,627 manufacturing incidents, among the largest verticals in the dataset. NetDiligence 2025 notes manufacturing losses held at five-year lows, which reflects claim severity rather than absence of exposure.\n")
    L.append("[Back to the learning index](00-start-here.md)")
    write("learn/07-sector-overlay-ot.md", "\n".join(L))

    # sources
    L = [front("CSSF sources and methodology", "sources", "learn", ["cssf", "sources", "security-reports"])]
    L.append("# Sources and methodology\n")
    L.append("Every figure used in the workbook appears below with the document of origin. Where a widely repeated figure was not verifiable, the framework cut the figure rather than carry the figure.\n")
    L.append("## Where to find the reports\n")
    L.append("Most sources here are annual security reports. [Awesome Annual Security Reports](https://github.com/jacobdjwilson/awesome-annual-security-reports), a curated GitHub list maintained by Jacob Wilson and its contributors, gathers freely available annual security reports in one place and made the research for this framework faster. Thank you to the maintainer and every contributor.\n")
    L.append("## Source list\n")
    L.append("| Source | Findings used |")
    L.append("| --- | --- |")
    for s in D["sources"]:
        L.append(f"| {s['source']} | {cell(s['findings'])} |")
    L.append("")
    L.append("## Honesty note\n")
    L.append("Insurance and telemetry findings are correlations from claims, incident response casework, and self-reported survey data. They are not proof of cause. Treat weights as priorities rather than guarantees.\n")
    L.append("[Back to the learning index](00-start-here.md)")
    write("learn/08-sources.md", "\n".join(L))


# ------------------------------------------------------------------ projects
def money(n):
    return f"${n:,}"


def project_pages():
    WORDS = {8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
    NP = len(PROJ) - 1
    npw = WORDS.get(NP, str(NP))
    L = [front(f"The {npw} critical projects", "critical-projects", "projects", ["cssf", "security-roadmap", "ransomware", "cyber-resilience"])]
    L.append(f"# The {npw} critical projects\n")
    L.append(f"These {npw} projects close the gaps behind long, costly business disruptions. Each project maps to CSSF controls, loss scenarios, and a project in the NIST CSF 2.0 CSSF roadmap. Start with the prerequisite. None of the {npw} projects moves forward without a named owner. Projects 9 and 10 joined the list in version 2.1, after the ARTEX stress test found application testing and service account keys were the two controls the attacks relied on most.\n")
    L.append(f"![The {npw} critical projects mapped to CSSF areas and loss scenarios](../assets/critical-projects.png)\n")
    L.append("## At a glance\n")
    L.append("| # | Project | Primary CSSF controls | Loss scenarios | Roadmap project |")
    L.append("| --- | --- | --- | --- | --- |")
    for p in PROJ:
        sc = sorted({s for r in p["controls_primary"] for s in CTRL[r]["scenarios"]})
        L.append(f"| {p['number'] or 'Prerequisite'} | [{p['short']}]({p['slug']}.md) | {', '.join(p['controls_primary'])} | {', '.join(sc) or 'None'} | {', '.join(p['roadmap'])} |")
    L.append("")
    t1 = [c["ref"] for c in D["controls"] if c["tier"] == "Tier 1"]
    cov_prim = [r for r in t1 if any(r in p["controls_primary"] for p in PROJ)]
    cov_sup = [r for r in t1 if r not in cov_prim and any(r in p["controls_supporting"] for p in PROJ)]
    L.append("## Tier 1 coverage\n")
    NUM = {10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen"}
    nt = NUM.get(len(t1), str(len(t1)))
    npr = f"All {nt}" if len(cov_prim) == len(t1) else f"{len(cov_prim)} of the {nt}"
    L.append(f"The {nt} Tier 1 controls carry the floor rule. {npr} appear as a primary control in at least one project: {', '.join(cov_prim)}. " + (f"The remaining Tier 1 controls ({', '.join(cov_sup)}) appear as supporting controls." if cov_sup else "") + "\n")
    miss = [r for r in t1 if r not in cov_prim]
    if miss:
        L.append(f"\n{', '.join(miss)} needs its own work. The authoritative inventory comes from roadmap project PRJ-06, which feeds Project 4 and every coverage number in the workbook. Plan the inventory alongside Project 4.\n")
    L.append(f"## How to plan the {npw} projects\n")
    L.append("1. Name the executive owner and sign the [delegation memo](templates/executive-owner-authority-memo.md).")
    L.append("2. Fill the [critical processes worksheet](../templates/critical-processes.csv). The worksheet defines the critical asset column and the cost of a five-day outage.")
    L.append("3. Score the CSSF with the [workbook](../workbook/README.md) or the [base self-assessment](../tools/cssf-base-self-assessment.html). Start with every Tier 1 control scored No, under 50 percent coverage, or resting on assertion.")
    L.append("4. Open the [projects planner](templates/projects-planner.csv). Assign an owner, a start date, and a due date to each project.")
    L.append("5. Work each project through its 30, 60, and 90 day plan. Keep the evidence each page lists.")
    L.append("6. Report monthly on the Tier 1 controls and quarterly to the board or sponsor with the [board report template](../templates/board-report.md).\n")
    L.append("## Planning resources\n")
    L.append("| Resource | Use |")
    L.append("| --- | --- |")
    L.append("| [Project charter](templates/project-charter.md) | One page for each project: goal, owner, scope, budget, metrics, risks |")
    L.append(f"| [Projects planner](templates/projects-planner.csv) | Track owner, dates, budget, and status for all {WORDS.get(len(PROJ), len(PROJ))} items |")
    L.append("| [Executive owner authority memo](templates/executive-owner-authority-memo.md) | Written authority to isolate systems during an attack |")
    L.append("| [Identity hardening checklist](templates/identity-hardening-checklist.md) | Project 1 working checklist |")
    L.append("| [Recovery plan worksheet](templates/recovery-plan-worksheet.md) | Project 2 recovery targets and test plan |")
    L.append("| [KEV patch tracker](templates/kev-patch-tracker.csv) | Project 3 exploited vulnerability tracking |")
    L.append("| [Asset master list](templates/asset-master-list.csv) | Project 4 devices, applications, cloud services, and accounts with owners |")
    L.append("| [External exposure register](templates/external-exposure-register.csv) | Project 4 exposed systems and end-of-life edge devices |")
    L.append("| [Payment verification procedure](templates/payment-verification-procedure.md) | Project 5 callback and dual approval procedure |")
    L.append("| [Monitoring and response worksheet](templates/monitoring-and-response-worksheet.md) | Project 6 coverage, authority, and call test |")
    L.append("| [Vendor access register](templates/vendor-access-register.csv) | Project 7 vendor accounts and access paths |")
    L.append("| [Tabletop exercise kit](templates/tabletop-exercise-kit.md) | Project 8 three scenarios with injects and decision prompts |")
    L.append("| [Application register](templates/application-register.csv) | Project 9 public applications, logins, testing, and abuse controls |")
    L.append("| [Data and access review checklist](templates/data-and-access-review-checklist.md) | Project 10 sensitive data, ghost accounts, offboarding, keys, and AI tools |")
    L.append("| [NIST CSF 2.0 CSSF roadmap](roadmap/README.md) | The 16-project roadmap with cost bands and subcategory mapping |")
    L.append("")
    L.append("## Planning estimates\n")
    L.append("Each project page shows estimates from the roadmap for a reference organization of 500 employees with Microsoft 365 E3. Treat the figures as planning inputs for ranking, not quotes. Replace the figures with real quotes as soon as you have them. See the [roadmap notes](roadmap/README.md).\n")
    L.append("[Back to the index](../README.md)")
    write("projects/README.md", "\n".join(L))

    for p in PROJ:
        L = [front(f"Project {p['number']}: {p['short']}" if p["number"] else "Prerequisite: name one executive owner", p["slug"], "projects", ["cssf", "security-roadmap", "critical-projects"])]
        head = f"Project {p['number']}: {p['title']}" if p["number"] else "Prerequisite: Name one executive owner"
        L.append(f"# {head}\n")
        sc = sorted({s for r in p["controls_primary"] + p["controls_supporting"] for s in CTRL[r]["scenarios"]})
        rm = [ROAD[i] for i in p["roadmap"]]
        L.append("| Primary CSSF controls | Supporting controls | Loss scenarios | Roadmap project |")
        L.append("| --- | --- | --- | --- |")
        L.append(f"| {', '.join(p['controls_primary'])} | {', '.join(p['controls_supporting'])} | {', '.join(sc) or 'None'} | {', '.join(p['roadmap'])} |\n")
        L.append("## What you do\n")
        L.append(f"{p['what_you_do']}\n")
        if p["why"]:
            L.append("## Why\n")
            L.append(f"{p['why']}\n")
        if p["it_calls_this"]:
            L.append("## What your IT team calls this\n")
            L.append(f"{p['it_calls_this']}\n")
        L.append("## CSSF controls this project closes\n")
        L.append("| Ref | Role | What the control covers | Weight | Tier |")
        L.append("| --- | --- | --- | --- | --- |")
        for r in p["controls_primary"]:
            c = CTRL[r]
            L.append(f"| [{r}](../learn/areas/{AREA_BY_NAME[c['area']]['slug']}.md#{r.lower()}) | Primary | {cell(c['scope'])} | {c['weight']} | {c['tier']} |")
        for r in p["controls_supporting"]:
            c = CTRL[r]
            L.append(f"| [{r}](../learn/areas/{AREA_BY_NAME[c['area']]['slug']}.md#{r.lower()}) | Supporting | {cell(c['scope'])} | {c['weight']} | {c['tier']} |")
        L.append("")
        L.append("## Evidence to demand\n")
        for r in p["controls_primary"]:
            L.append(f"- **{r}.** {CTRL[r]['evidence']}")
        L.append("")
        L.append("## Questions to ask your IT team or vendor\n")
        for q in p["ask"]:
            L.append(f"- {q}")
        L.append("")
        L.append("## 30, 60, and 90 day plan\n")
        L.append("**Days 1 to 30**\n")
        for x in p["first_30"]:
            L.append(f"- [ ] {x}")
        L.append("\n**Days 31 to 60**\n")
        for x in p["plan_60"]:
            L.append(f"- [ ] {x}")
        L.append("\n**Days 61 to 90**\n")
        for x in p["plan_90"]:
            L.append(f"- [ ] {x}")
        L.append("")
        L.append("## Done when\n")
        for x in p["done"]:
            L.append(f"- {x}")
        L.append("")
        L.append("## Common pitfalls\n")
        for x in p["pitfalls"]:
            L.append(f"- {x}")
        L.append("")
        L.append("## Roadmap planning estimate\n")
        L.append("Estimates come from the NIST CSF 2.0 CSSF roadmap for a reference organization. They rank effort and cost. They are not quotes.\n")
        for r in rm:
            shared = " (shared with another project)" if r["id"] in p["roadmap_shared"] else ""
            L.append(f"### {r['id']}: {r['name']}{shared}\n")
            L.append(f"**Objective.** {r['objective']}\n")
            L.append(f"**Scope.** {r['scope']}\n")
            L.append("**Key deliverables.**\n")
            for d_ in r["deliverables"]:
                L.append(f"- {d_}")
            L.append("")
            L.append(f"**Success metrics.** {r['success_metrics']}\n")
            L.append("| Owner role | Phase | Months | Dependencies | Cost band | Implementation | Annual run | Three-year | Internal hours | Confidence |")
            L.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
            L.append(f"| {r['owner_role']} | {r['phase']} | {r['start_month']} to {r['end_month']} | {', '.join(r['dependencies']) or 'None'} | {r['cost_band']} | {money(r['impl_cost'])} | {money(r['run_cost'])} | {money(r['three_year_cost'])} | {r['effort_hours']} | {r['cost_confidence']} |\n")
            L.append(f"**Cost basis.** {r['cost_basis']}\n")
            L.append(f"**Ways to lower cost.** {r['cost_levers']}\n")
        if rm:
            L.append(f"Reference profile: {rm[0]['reference_profile']}. Pricing date: {rm[0]['pricing_date']}.\n")
        L.append("---\n")
        prev = PROJ[p["number"] - 1] if p["number"] > 0 else None
        nxt = PROJ[p["number"] + 1] if p["number"] < len(PROJ) - 1 else None
        nav = [f"[All {npw} projects](README.md)"]
        if prev:
            nav.insert(0, f"[Previous: {prev['short']}]({prev['slug']}.md)")
        if nxt:
            nav.append(f"[Next: {nxt['short']}]({nxt['slug']}.md)")
        L.append(" | ".join(nav))
        write(f"projects/{p['slug']}.md", "\n".join(L))

    write_csv("projects/templates/projects-planner.csv",
              ["item", "project", "primary_cssf_controls", "roadmap_project", "owner_name", "owner_role", "start_date", "due_date", "budget_usd", "status", "percent_complete", "evidence_location", "notes"],
              [[p["number"] or "Prerequisite", p["short"], " ".join(p["controls_primary"]), " ".join(p["roadmap"]), "", "", "", "", "", "Not started", "0", "", ""] for p in PROJ])


# ------------------------------------------------------------------ the self-assessment tool
def font_css():
    out = []
    for fam, f in (("Inter Variable", "inter-latin-wght-normal.woff2"), ("JetBrains Mono Variable", "jetbrains-mono-latin-wght-normal.woff2")):
        b = base64.b64encode((ROOT / "scripts" / "fonts" / f).read_bytes()).decode()
        out.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2")}}')
    return "\n".join(out)


def tool():
    t = (ROOT / "scripts" / "tool-template.html").read_text(encoding="utf-8")
    controls = []
    for c in D["controls"]:
        projs = [n for n, k in PROJ_OF_CTRL.get(c["ref"], []) if k == "primary"]
        controls.append(dict(
            ref=c["ref"], area=c["area"], scope=c["scope"], question=c["business_question"], technical=c["technical_question"],
            weight=c["weight"], tier1=1 if c["tier"] == "Tier 1" else 0, risk=c["risk_if_absent"], evidence=c["evidence"],
            scenarios=c["scenarios"], nist=c["nist"], iso=c["iso"]["primary"] + c["iso"]["supporting"],
            cis=c["cis"]["primary"] + c["cis"]["supporting"],
            projects=tool_projects(c["ref"])))
    payload = dict(controls=controls, areas=[dict(name=a["name"], code=a["code"], slug=a["slug"]) for a in D["areas"]], version=META["version"], reviewed=META["last_reviewed"])
    wb_url = f"{SITE['repo_url']}/raw/{SITE['branch']}/workbook/CSSF-v2_1.xlsx"
    t = t.replace("__WORKBOOK_URL__", wb_url)
    t = t.replace("/*__FONTS__*/", font_css())
    t = t.replace("/*__DATA__*/", json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    (ROOT / "tools").mkdir(exist_ok=True)
    (ROOT / "tools" / "cssf-base-self-assessment.html").write_text(t, encoding="utf-8")


def tool_projects(ref):
    nums = projects_for(ref)
    out = [dict(n=n, t=PROJ_BY_NUM[n]["short"]) for n in nums]
    if not any(k == "primary" for _, k in PROJ_OF_CTRL.get(ref, [])):
        for p in ROAD.values():
            if ref in p["primary_controls"]:
                out.append(dict(n=-1, t=f"{p['id']}, {p['name']}"))
                break
    return out


def projects_for(ref):
    prim = [n for n, k in PROJ_OF_CTRL.get(ref, []) if k == "primary"]
    if prim:
        return prim
    return [n for n, k in PROJ_OF_CTRL.get(ref, [])][:2]


def main():
    for a in D["areas"]:
        write(f"learn/areas/{a['slug']}.md", area_page(a))
    n_long = crosswalk_long()
    crosswalk_matrix()
    nr, ir, cr = nist_reverse(), iso_reverse(), cis_reverse()
    crosswalk_pages(n_long, nr, ir, cr)
    templates()
    learn_pages()
    project_pages()
    if (ROOT / "scripts" / "tool-template.html").exists():
        tool()
    print(f"Built {len(D['areas'])} area pages, crosswalks ({n_long} mappings), templates, learn pages, projects, and the tool.")


if __name__ == "__main__":
    main()
