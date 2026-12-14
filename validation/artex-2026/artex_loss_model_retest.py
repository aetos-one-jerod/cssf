"""Re-test: the December 14, 2026 revised CSSF against the ARTEX loss model.

Folded requirements (former addenda) now live inside host controls:
  NW5 <- APPSEC, RATE      ID1 <- EXTAUTH        DV2 <- PATCH48
  UP1 <- AUTOCONTAIN, DECEPT   ID3 <- SECRETS, WLCA   PA2 <- WLCA (vendor apps)
  NW4 <- EGRESS, CPV
The CSSF scores one Yes, one coverage figure, and one verification tier per control. A compound
control scored at host strength x does not guarantee each folded part runs at x. The dilution factor d
sets the folded part's effective strength to x * d. d = 1 means every part runs as scored.
AP6 is new: web app foothold to build pipeline tampering and checkout skimming (Huntress, December 2026),
a path no CSSF control names. PIPE is a hypothetical pipeline and page integrity control.
"""
import sys
sys.argv = [sys.argv[0]]
src = open('artex_loss_model.py').read().split('if __name__ == "__main__":')[0]
exec(src)
import numpy as np, json

calibrate(0.20, 0.25)
FOLD = {"NW5": ["APPSEC", "RATE"], "ID1": ["EXTAUTH"], "DV2": ["PATCH48"], "UP1": ["AUTOCONTAIN", "DECEPT"],
        "ID3": ["SECRETS", "WLCA"], "NW4": ["EGRESS", "CPV"]}
BASE_ADD = 0.10

def revised(base, raised, strength, d):
    prof = dict(base)
    for k in raised: prof[k] = strength
    for host, parts in FOLD.items():
        if host in raised:
            for a in parts: prof[a] = max(prof.get(a, BASE_ADD), strength * d)
    return prof

TIER1_REV = TIER1 + ["NW5"]
concurrent = [k for k in PATHS if not k.startswith("AP3")]
L = band_loss(BANDS["$50M to $300M"])

def metrics(prof):
    r = run(prof)
    p_any = 1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)
    el = sum(r[k]["p"] * r[k]["mag"] * L for k in concurrent)
    return dict(p_any=float(p_any.mean()), p5=float(np.percentile(p_any,5)), p95=float(np.percentile(p_any,95)),
                el=float(el.mean()), ap3=float(r["AP3 Trusted vendor app abuse"]["p"].mean()),
                paths={k: float(v["p"].mean()) for k, v in r.items()},
                race={k: float(v["race"]) for k, v in r.items()})

out = {}
out["Typical"] = metrics(typical)
out["Original floor"] = metrics(floor)
out["Original full"] = metrics(full)
out["Original full + addenda"] = metrics(plus)
for d in (1.0, 0.6, 0.3):
    out[f"Revised floor d={d}"] = metrics(revised(typical, TIER1_REV, FLOOR_STRENGTH, d))
    out[f"Revised full d={d}"] = metrics(revised(typical, CSSF, FULL_STRENGTH, d))
base = out["Typical"]["el"]
for k, v in out.items():
    print(f"{k:28s} P_any={v['p_any']:.4f} [{v['p5']:.4f},{v['p95']:.4f}] EL=${v['el']:>8,.0f} red={100*(1-v['el']/base):5.1f}% AP3={v['ap3']:.4f}")
print()
for k in ("Original floor", "Revised floor d=1.0", "Revised floor d=0.6", "Original full", "Revised full d=1.0", "Revised full d=0.6"):
    print(k, {p[:4]: round(x, 4) for p, x in out[k]["paths"].items()}, "race", {p[:4]: round(x, 2) for p, x in out[k]["race"].items()})

# --- AP6: web app to pipeline tampering and skimming, not in the original model ---
E["ap6_nw5"] = pert(.15,.30,.50); E["ap6_appsec"] = pert(.20,.35,.55); E["ap6_dv2"] = pert(.05,.15,.35); E["ap6_patch48"] = pert(.30,.50,.75)
E["ap6_dv1"] = pert(.15,.35,.55); E["ap6_dv5"] = pert(.02,.08,.20); E["ap6_pipe"] = pert(.40,.65,.85)
E["d_ap6_nw4"] = pert(.15,.30,.50); E["d_ap6_dv1"] = pert(.25,.45,.65); E["d_ap6_decept"] = pert(.15,.30,.50)
PATHS_ALL = dict(PATHS)
PATHS["AP6 Web app to pipeline tampering and skimming"] = dict(
    stages=[(0.40, [("NW5","ap6_nw5"),("APPSEC","ap6_appsec"),("DV2","ap6_dv2"),("PATCH48","ap6_patch48")]),
            (0.85, [("DV1","ap6_dv1"),("DV5","ap6_dv5"),("PIPE","ap6_pipe")])],
    detect=[("NW4","d_ap6_nw4"),("DV1","d_ap6_dv1"),("DECEPT","d_ap6_decept")],
    ta=(1.0, 1.2), mult=1.0, mag=[("DA5","m_da5")])
print("\nAP6 (calibrated with the same first-stage scaling as the other paths)")
for label, prof in (("Typical", typical), ("Original full", full),
                    ("Revised full d=1.0", revised(typical, CSSF, FULL_STRENGTH, 1.0)),
                    ("Revised full d=0.6", revised(typical, CSSF, FULL_STRENGTH, 0.6))):
    for pipe in (0.10, FULL_STRENGTH):
        pr = dict(prof); pr["PIPE"] = pipe
        r = run(pr)
        print(f"  {label:22s} PIPE={pipe:.2f}  P(AP6)={r['AP6 Web app to pipeline tampering and skimming']['p'].mean():.4f}")
json.dump(out, open("results_retest.json", "w"), indent=1)
