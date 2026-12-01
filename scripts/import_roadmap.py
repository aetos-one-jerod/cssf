#!/usr/bin/env python3
"""Import projects/roadmap/nist-csf2-cssf-roadmap.csv into data/roadmap.json and data/nist-csf-2.0.json.

Usage: python3 scripts/import_roadmap.py
Needs Python 3.8 or later. No third-party packages.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "projects" / "roadmap" / "nist-csf2-cssf-roadmap.csv", encoding="utf-8-sig", newline="")))

def split(s):
    return [x.strip() for x in (s or "").split(",") if x.strip()]

projects, subcats, cats = {}, {}, {}
for r in rows:
    pid = r["project_id"]
    if pid not in projects:
        projects[pid] = dict(
            id=pid, name=r["project_name"], rank=int(r["priority_rank"]), priority=r["priority_level"],
            objective=r["project_objective"], scope=r["project_scope"],
            deliverables=[x for x in r["key_deliverables"].split("|") if x],
            success_metrics=r["success_metrics"], owner_role=r["owner_role"], dependencies=split(r["dependencies"]),
            phase=r["phase"], start_month=int(r["planned_start_month"]), end_month=int(r["planned_end_month"]),
            duration_months=int(r["duration_months"]), cost_band=r["cost_band"],
            impl_cost=int(float(r["est_implementation_cost_usd"])), run_cost=int(float(r["est_annual_run_cost_usd"])),
            three_year_cost=int(float(r["est_three_year_cost_usd"])), three_year_250=int(float(r["est_three_year_cost_250_emp_usd"])),
            three_year_1000=int(float(r["est_three_year_cost_1000_emp_usd"])), effort_hours=int(float(r["est_internal_effort_hours"])),
            cost_confidence=r["cost_confidence"], cost_basis=r["cost_basis"], cost_levers=r["cost_optimization_levers"],
            reference_profile=r["cost_reference_profile"], pricing_date=r["cost_pricing_date"],
            primary_controls=split(r["cssf_primary_controls"]), supporting_controls=split(r["cssf_supporting_controls"]),
            areas=split(r["cssf_areas"]), highest_tier=r["cssf_highest_tier"], tier1_count=int(float(r["cssf_tier1_control_count"])),
            floor_rule_impact=r["cssf_floor_rule_impact"], verification_target=r["cssf_verification_target"],
            scenarios=r["cssf_loss_scenarios"], subcategories=[])
    projects[pid]["subcategories"].append(dict(id=r["csf_subcategory_id"], mapping=r["mapping_type"]))
    subcats[r["csf_subcategory_id"]] = dict(text=r["csf_subcategory_text"], category=r["csf_category_id"], function=r["csf_function"])
    cats[r["csf_category_id"]] = dict(name=r["csf_category_name"], function=r["csf_function"])

(ROOT / "data" / "roadmap.json").write_text(json.dumps(dict(projects=list(projects.values())), indent=1, ensure_ascii=False), encoding="utf-8")
(ROOT / "data" / "nist-csf-2.0.json").write_text(json.dumps(dict(categories=cats, subcategories=subcats), indent=1, ensure_ascii=False), encoding="utf-8")
print(f"Imported {len(projects)} roadmap projects, {len(subcats)} subcategories, {len(cats)} categories.")
