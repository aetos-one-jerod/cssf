#!/usr/bin/env python3
"""Import the CSSF workbook into data/cssf-v2.json.

Usage: python3 scripts/import_workbook.py workbook/CSSF-v2_1.xlsx
Needs Python 3.8 or later and openpyxl (pip install openpyxl).

The workbook is the source of truth for controls, weights, tiers, evidence,
scenarios, cadence, and the workbook crosswalk columns. The ISO/IEC 27002 and
CIS Controls mappings live in data/crosswalk-iso-cis.json and merge in here.
"""
import json, pathlib, sys, warnings
import openpyxl

warnings.filterwarnings("ignore")
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "workbook" / "CSSF-v2_1.xlsx"
wb = openpyxl.load_workbook(src)
extra = json.loads((ROOT / "data" / "crosswalk-iso-cis.json").read_text(encoding="utf-8"))

def val(ws, ref):
    v = ws[ref].value
    return "" if v is None else str(v).strip()

AREA_META = {
    "Govern Your Risk": ("GV", "govern"),
    "Protect Your Identities": ("ID", "identities"),
    "Protect Your Devices": ("DV", "devices"),
    "Protect Your Networks": ("NW", "networks"),
    "Protect Your Data": ("DA", "data"),
    "Protect Your People": ("PE", "people"),
    "Protect Your Partnerships": ("PA", "partnerships"),
    "Protect Your Uptime": ("UP", "uptime"),
}

# controls
full = wb["CSSF v2.1 Full"]
cw = wb["Crosswalk"]
rem = wb["Remediation Plan"]
bands = {val(rem, f"A{r}"): val(rem, f"F{r}") for r in range(5, 43) if val(rem, f"A{r}")}
cwmap = {}
for r in range(5, 43):
    ref = val(cw, f"A{r}")
    cwmap[ref] = dict(
        nist=[x.strip() for x in val(cw, f"F{r}").split(",") if x.strip()],
        cpg=val(cw, f"G{r}"), winter_shield=val(cw, f"H{r}"),
        insurance=val(cw, f"I{r}"), ten_k=val(cw, f"J{r}"))
controls = []
for r in range(5, 43):
    ref = val(full, f"A{r}")
    x = extra["mappings"][ref]
    controls.append(dict(
        ref=ref, area=val(full, f"B{r}"), scope=val(full, f"C{r}"),
        business_question=val(full, f"D{r}"), technical_question=val(full, f"E{r}"),
        weight=int(full[f"L{r}"].value), tier=val(full, f"M{r}"),
        risk_if_absent=val(full, f"S{r}"), evidence=val(full, f"T{r}"),
        weight_basis=val(full, f"U{r}"), remediation_band=bands[ref],
        nist=cwmap[ref]["nist"], cisa_cpg=cwmap[ref]["cpg"],
        winter_shield=cwmap[ref]["winter_shield"], insurance_control=cwmap[ref]["insurance"],
        ten_k_risks=cwmap[ref]["ten_k"], iso=x["iso"], cis=x["cis"]))

areas = []
for c in controls:
    if not areas or areas[-1]["name"] != c["area"]:
        code, slug = AREA_META[c["area"]]
        areas.append(dict(name=c["area"], code=code, slug=slug, controls=[]))
    areas[-1]["controls"].append(c["ref"])

# scenarios
ls = wb["Loss Scenarios"]
scenarios, cur = [], None
for r in range(5, 12):
    if not (val(ls, f"A{r}")[:1] == "S" and val(ls, f"A{r}")[1:].isdigit()):
        continue
    scenarios.append(dict(id=val(ls, f"A{r}"), name=val(ls, f"B{r}").split(". ", 1)[1], note=val(ls, f"F{r}"), chain=[]))
by_id = {s["id"]: s for s in scenarios}
for r in range(12, 93):
    a, b = val(ls, f"A{r}"), val(ls, f"B{r}")
    if len(a) > 3 and a[0] == "S" and a[1].isdigit() and a[2] == ".":
        cur = by_id[a[:2]]
    elif cur and len(a) == 3 and b and a != "Ref":
        cur["chain"].append(dict(ref=a, stage=b))
for c in controls:
    c["scenarios"] = [s["id"] for s in scenarios if any(x["ref"] == c["ref"] for x in s["chain"])]

# scoring keys
sk = wb["Scoring Keys"]
verification = [dict(name=val(sk, f"B{r}"), multiplier=float(sk[f"C{r}"].value), meaning=val(sk, f"D{r}")) for r in range(6, 11)]
control_tiers = [dict(tier=val(sk, f"B{r}"), weight_range=val(sk, f"C{r}"), meaning=val(sk, f"D{r}")) for r in range(14, 17)]
floor_rules = [dict(rule=val(sk, f"B{r}"), text=val(sk, f"D{r}")) for r in range(18, 21)]

# critical processes columns
cp = wb["Critical Processes"]
cp_cols = [val(cp, f"{c}4") for c in "ABCDEFGHIJKLM"]

# cadence
cd = wb["Cadence & Ownership"]
activities = [dict(activity=val(cd, f"A{r}"), frequency=val(cd, f"B{r}"), scope=val(cd, f"C{r}")) for r in range(6, 12)]
indicators = [dict(indicator=val(cd, f"A{r}"), control=val(cd, f"B{r}"), measure=val(cd, f"C{r}"), frequency=val(cd, f"D{r}"), target=val(cd, f"E{r}"), owner=val(cd, f"F{r}")) for r in range(15, 31)]

# OT overlay
ot = wb["Sector Overlay - OT"]
ot_controls = [dict(ref=val(ot, f"A{r}"), weight=int(ot[f"B{r}"].value), tier=val(ot, f"C{r}"), question=val(ot, f"D{r}"), risk_if_absent=val(ot, f"J{r}"), evidence=val(ot, f"K{r}")) for r in range(5, 10)]

# sources, validation, weight notes
so = wb["Sources & Methodology"]
sources = [dict(source=val(so, f"A{r}"), findings=val(so, f"B{r}")) for r in range(5, 38) if val(so, f"A{r}")]
vm = wb["Validation Method"]
validation = [dict(test=val(vm, f"A{r}"), method=val(vm, f"B{r}"), metric=val(vm, f"C{r}"), reporting_rule=val(vm, f"D{r}")) for r in range(5, 8)]
wd = wb["Weight Derivation"]
def first_text(ws, r):
    for col in "BCDEF":
        t = val(ws, f"{col}{r}")
        if t:
            return t
    return ""


weight_notes = [dict(topic=val(wd, f"A{r}"), text=first_text(wd, r)) for r in range(44, 51) if val(wd, f"A{r}")]

data = dict(
    meta=dict(name="Common Sense Security Framework", abbreviation="CSSF", version="2.1",
              release="Version 2.1, reconciled with the Govern area and tested against ARTEX agentic attacks", site="https://commonsenseframework.org/",
              maintainer="Aetos One", maintainer_url="https://aetosone.com/", last_reviewed="2026-12-14",
              control_count=len(controls), area_count=len(areas)),
    areas=areas, controls=controls, scenarios=scenarios,
    scoring=dict(verification=verification, control_tiers=control_tiers, floor_rules=floor_rules, floor_cap=0.6),
    critical_process_columns=cp_cols, cadence=dict(activities=activities, indicators=indicators),
    ot_overlay=ot_controls, sources=sources, validation=validation, weight_notes=weight_notes,
    iso_titles=extra["iso27002_2022"], cis_safeguards=extra["cis_v8_1_safeguards"], cis_controls=extra["cis_v8_1_controls"])
(ROOT / "data" / "cssf-v2.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"Imported {len(controls)} controls, {len(areas)} areas, {len(scenarios)} scenarios, {len(indicators)} indicators.")
