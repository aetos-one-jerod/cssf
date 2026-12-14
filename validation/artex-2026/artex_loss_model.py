"""Monte Carlo loss model: ARTEX-class attack paths against four control profiles.

Structure (FAIR-style, per targeting event):
  P(path k succeeds) = prod_s q_s * (1 - d * P(Td < Ta))
  q_s = b_s * prod_j (1 - e_js * x_j)
    b_s  : attacker success at stage s with no relevant control
    e_js : maximum reduction control j delivers at stage s (PERT prior)
    x_j  : profile strength of control j = coverage x CSSF verification multiplier
  d     = 1 - prod_j (1 - delta_j * x_j)       detection probability from telemetry
  Ta    : attacker time from foothold to objective (lognormal)
  Td    : defender time to detect and contain (mixture by UP1 and automation strength)
  Loss  = Lognormal(revenue band) * path multiplier * prod_m (1 - r_m * x_m)

All priors are labelled assumptions in the report. Seeds fixed for reproducibility.
"""
import numpy as np, json, sys

N = 200_000
rng = np.random.default_rng(20261214)

def pert(lo, mode, hi, n=N, lam=4.0):
    a = 1 + lam * (mode - lo) / (hi - lo)
    b = 1 + lam * (hi - mode) / (hi - lo)
    return lo + rng.beta(a, b, n) * (hi - lo)

# ---------------- profiles ----------------
CSSF = ["GV1","GV2","GV3","GV4","ID1","ID2","ID3","ID4","ID5","DV1","DV2","DV3","DV4","DV5",
        "NW1","NW2","NW3","NW4","NW5","DA1","DA2","DA3","DA4","DA5","PE1","PE2","PE3","PE4",
        "PA1","PA2","PA3","PA4","PA5","UP1","UP2","UP3","UP4","UP5"]
TIER1 = ["GV3","ID1","ID2","DV1","DV2","NW1","DA1","PA1","UP1","UP2"]
ADD = ["APPSEC","EXTAUTH","RATE","SECRETS","WLCA","CPV","EGRESS","DECEPT","AUTOCONTAIN","PATCH48"]

# Typical mid-market starting point (assumption, anchored where a source exists)
typical = {k: 0.30 for k in CSSF}
typical.update({
    "ID1": 0.20,  # phishing-resistant MFA adoption low
    "DV1": 0.50,  # EDR common, coverage partial
    "DV2": 0.26,  # DBIR 2026: 26% of KEV fully remediated
    "PA1": 0.25, "PA2": 0.25,  # SecurityScorecard 2026: 78% cover <50% of vendors
    "ID3": 0.25,  # Varonis 2025: 88% hold ghost users
    "UP1": 0.30, "NW1": 0.40, "NW4": 0.40, "ID4": 0.35, "NW5": 0.25, "DA3": 0.20,
})
for k in ADD: typical[k] = 0.10

FLOOR_STRENGTH = 0.85 * 0.70   # 85% coverage, Evidenced
FULL_STRENGTH = 0.95 * 0.85    # 95% coverage, Tested

floor = dict(typical); floor.update({k: FLOOR_STRENGTH for k in TIER1})
full = dict(typical); full.update({k: FULL_STRENGTH for k in CSSF})
plus = dict(full); plus.update({k: FULL_STRENGTH for k in ADD})
PROFILES = {"Typical": typical, "CSSF floor": floor, "CSSF full": full, "CSSF full + addenda": plus}

# ---------------- priors ----------------
# e: (lo, mode, hi) maximum stage reduction at full strength
E = {}
def e(key, lo, mo, hi): E[key] = pert(lo, mo, hi)

# Attack paths: list of stages, each (base, [(control, prior_key)])
PATHS = {
 "AP1 Peripheral app to records theft": dict(
    stages=[ (0.70, [("NW1","ap1_nw1"),("NW5","ap1_nw5"),("DV2","ap1_dv2"),("APPSEC","ap1_appsec"),("EXTAUTH","ap1_extauth"),("PATCH48","ap1_patch48")]),
             (0.90, [("DA3","ap1_da3"),("RATE","ap1_rate")]) ],
    detect=[("NW4","d_ap1_nw4"),("RATE","d_ap1_rate"),("DECEPT","d_ap1_decept")],
    ta=(2.0, 1.2), mult=1.0, mag=[("DA3","m_da3"),("DA5","m_da5"),("RATE","m_rate")]),
 "AP2 Cloud secret to control plane": dict(
    stages=[ (0.50, [("ID3","ap2_id3"),("NW5","ap2_nw5"),("SECRETS","ap2_secrets")]),
             (0.85, [("ID2","ap2_id2"),("DV3","ap2_dv3"),("NW1","ap2_nw1"),("WLCA","ap2_wlca")]),
             (0.90, [("DA3","ap2_da3")]) ],
    detect=[("ID4","d_ap2_id4"),("NW4","d_ap2_nw4"),("CPV","d_ap2_cpv"),("DECEPT","d_ap2_decept")],
    ta=(1.5, 1.2), mult=1.0, mag=[("DA3","m_da3"),("DA5","m_da5")]),
 "AP3 Trusted vendor app abuse": dict(
    stages=[ (0.90, [("PA2","ap3_pa2a"),("ID3","ap3_id3"),("PA1","ap3_pa1")]),
             (0.90, [("WLCA","ap3_wlca"),("PA2","ap3_pa2b")]) ],
    detect=[("ID4","d_ap3_id4"),("CPV","d_ap3_cpv")],
    ta=(1.0, 1.2), mult=0.6, mag=[("DA3","m_da3"),("DA5","m_da5")]),
 "AP4 Network intrusion to domain takeover": dict(
    stages=[ (0.60, [("NW1","ap4_nw1"),("DV2","ap4_dv2"),("NW5","ap4_nw5"),("ID1","ap4_id1"),("APPSEC","ap4_appsec"),("PATCH48","ap4_patch48")]),
             (0.90, [("DV1","ap4_dv1a"),("DV3","ap4_dv3a"),("EGRESS","ap4_egress")]),
             (0.80, [("ID2","ap4_id2"),("DV3","ap4_dv3b"),("ID3","ap4_id3")]),
             (0.90, [("NW3","ap4_nw3"),("DV1","ap4_dv1b")]) ],
    detect=[("DV1","d_ap4_dv1"),("NW4","d_ap4_nw4"),("ID4","d_ap4_id4"),("DECEPT","d_ap4_decept")],
    ta=(4.0, 1.2), mult=1.0, mag=[("DA1","m_da1"),("UP2","m_up2"),("DA3","m_da3b"),("UP3","m_up3")]),
 "AP5 Password spray on workforce sign-in": dict(
    stages=[ (0.30, [("ID1","ap5_id1")]),
             (0.80, [("ID2","ap5_id2"),("DA3","ap5_da3")]) ],
    detect=[("ID4","d_ap5_id4")],
    ta=(2.0, 1.2), mult=0.5, mag=[("DA3","m_da3"),("DA5","m_da5")]),
}

# Stage efficacy priors (assumptions; sources noted in report)
e("ap1_nw1",.10,.30,.50); e("ap1_nw5",.20,.45,.70); e("ap1_dv2",.05,.15,.35); e("ap1_appsec",.30,.55,.80)
e("ap1_extauth",.20,.40,.60); e("ap1_patch48",.05,.15,.30); e("ap1_da3",.10,.30,.50); e("ap1_rate",.30,.60,.85)
e("ap2_id3",.15,.35,.60); e("ap2_nw5",.10,.20,.35); e("ap2_secrets",.50,.75,.90)
e("ap2_id2",.20,.40,.60); e("ap2_dv3",.15,.30,.50); e("ap2_nw1",.10,.25,.45); e("ap2_wlca",.50,.75,.90); e("ap2_da3",.10,.30,.50)
e("ap3_pa2a",.10,.25,.45); e("ap3_id3",.10,.20,.35); e("ap3_pa1",.05,.15,.30); e("ap3_wlca",.50,.80,.95); e("ap3_pa2b",.15,.35,.55)
e("ap4_nw1",.15,.30,.50); e("ap4_dv2",.05,.15,.35); e("ap4_nw5",.15,.30,.50); e("ap4_id1",.30,.50,.70); e("ap4_appsec",.20,.35,.55); e("ap4_patch48",.40,.65,.85)
e("ap4_dv1a",.30,.60,.85); e("ap4_dv3a",.10,.25,.45); e("ap4_egress",.20,.45,.70)
e("ap4_id2",.30,.55,.80); e("ap4_dv3b",.15,.35,.60); e("ap4_id3",.10,.25,.40)
e("ap4_nw3",.20,.45,.70); e("ap4_dv1b",.20,.40,.60)
e("ap5_id1",.95,.99,.999); e("ap5_id2",.10,.25,.40); e("ap5_da3",.10,.25,.40)
# detection priors
for k,(lo,mo,hi) in {"d_ap1_nw4":(.15,.30,.50),"d_ap1_rate":(.30,.50,.70),"d_ap1_decept":(.20,.40,.60),
    "d_ap2_id4":(.20,.40,.60),"d_ap2_nw4":(.15,.30,.50),"d_ap2_cpv":(.30,.55,.75),"d_ap2_decept":(.30,.50,.70),
    "d_ap3_id4":(.15,.35,.55),"d_ap3_cpv":(.20,.40,.60),
    "d_ap4_dv1":(.40,.60,.80),"d_ap4_nw4":(.20,.35,.50),"d_ap4_id4":(.20,.35,.50),"d_ap4_decept":(.30,.50,.70),
    "d_ap5_id4":(.30,.50,.70)}.items(): e(k,lo,mo,hi)
# magnitude reduction priors
for k,(lo,mo,hi) in {"m_da3":(.10,.25,.40),"m_da5":(.05,.15,.25),"m_rate":(.30,.55,.80),
    "m_da1":(.10,.25,.40),"m_up2":(.05,.15,.30),"m_da3b":(.05,.15,.25),"m_up3":(.05,.10,.20)}.items(): e(k,lo,mo,hi)

# defender time to detect and contain (hours), lognormal (median, sigma)
TD = {"none": (40.0, 0.8),   # no 24x7: Korea detection 15.4h, 41.7h, 67.7h
      "human": (4.0, 0.8),   # 24x7 human: ReliaQuest mean MTTC 6.3h without automation
      "auto": (0.1, 0.8)}    # automated: ReliaQuest 3 min, <5 min with agent
def lognorm(med, sig, n=N): return np.exp(np.log(med) + sig * rng.standard_normal(n))
TD_DRAW = {k: lognorm(*v) for k, v in TD.items()}

BANDS = {"Under $50M": 142_000, "$50M to $300M": 374_000, "$300M to $2B": 1_880_000}  # NetDiligence 2025 Table 3
SIGMA = 1.6
Z = rng.standard_normal(N)
def band_loss(mean): mu = np.log(mean) - SIGMA**2/2; return np.exp(mu + SIGMA*Z)

K = {"main": 1.0, "ap3": 1.0}
def run(profile, prior_override=None):
    x = profile
    U = rng.random(N)  # shared uniform for response-model mixture
    out = {}
    for name, p in PATHS.items():
        q = np.ones(N)
        for i, (base, ctrls) in enumerate(p["stages"]):
            kk = (K["ap3"] if name.startswith("AP3") else K["main"]) if i == 0 else 1.0
            s = np.full(N, min(base * kk, 1.0))
            for c, key in ctrls:
                ev = prior_override.get(key, E[key]) if prior_override else E[key]
                s = s * (1 - ev * x[c])
            q *= s
        d = np.ones(N)
        for c, key in p["detect"]:
            ev = prior_override.get(key, E[key]) if prior_override else E[key]
            d *= (1 - ev * x[c])
        d = 1 - d
        ta = lognorm(*p["ta"])
        # response mixture: automated with prob x_auto, else human 24x7 with prob UP1, else none
        pa = x["AUTOCONTAIN"]; ph = x["UP1"]
        td = np.where(U < pa, TD_DRAW["auto"], np.where(U < pa + (1-pa)*ph, TD_DRAW["human"], TD_DRAW["none"]))
        stop = d * (td < ta)
        psucc = q * (1 - stop)
        mag = np.ones(N) * p["mult"]
        for c, key in p["mag"]:
            mag *= (1 - E[key] * x[c])
        out[name] = dict(p=psucc, mag=mag, race=(td < ta).mean(), detect=d.mean())
    return out

def summarize():
    res = {}
    for pname, prof in PROFILES.items():
        r = run(prof)
        concurrent = [k for k in PATHS if not k.startswith("AP3")]
        p_any = 1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)
        row = {"paths": {k: dict(p_mean=float(v["p"].mean()), p5=float(np.percentile(v["p"],5)), p95=float(np.percentile(v["p"],95)),
                                 race=float(v["race"]), detect=float(v["detect"])) for k, v in r.items()},
               "p_any_mean": float(p_any.mean()), "p_any_p5": float(np.percentile(p_any,5)), "p_any_p95": float(np.percentile(p_any,95))}
        row["bands"] = {}
        for b, mean in BANDS.items():
            L = band_loss(mean)
            el = sum(r[k]["p"] * r[k]["mag"] * L for k in concurrent)  # expected loss per campaign, per draw
            # simulated outcome: Bernoulli per path
            sim = np.zeros(N)
            for k in concurrent:
                hit = rng.random(N) < r[k]["p"]
                sim += hit * r[k]["mag"] * L
            row["bands"][b] = dict(el_mean=float(el.mean()), el_p5=float(np.percentile(el,5)), el_p95=float(np.percentile(el,95)),
                                   sim_p95=float(np.percentile(sim,95)), sim_p99=float(np.percentile(sim,99)),
                                   p_loss_over_1m=float((sim>1_000_000).mean()))
            # AP3 separate: conditional on your vendor being compromised
            el3 = r["AP3 Trusted vendor app abuse"]["p"] * r["AP3 Trusted vendor app abuse"]["mag"] * L
            row["bands"][b]["ap3_el_mean"] = float(el3.mean())
        res[pname] = row
    return res

def tornado(base_profile, step_to, controls):
    """Marginal value: move one control from base to step_to strength, report drop in P(any) and band-2 EL."""
    concurrent = [k for k in PATHS if not k.startswith("AP3")]
    L = band_loss(BANDS["$50M to $300M"])
    def metrics(prof):
        r = run(prof)
        p_any = (1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)).mean()
        el = sum((r[k]["p"]*r[k]["mag"]*L).mean() for k in concurrent)
        el3 = (r["AP3 Trusted vendor app abuse"]["p"]).mean()
        return p_any, el, el3
    b = metrics(base_profile)
    rows = []
    for c in controls:
        prof = dict(base_profile); prof[c] = step_to
        m = metrics(prof)
        rows.append((c, b[0]-m[0], b[1]-m[1], b[2]-m[2]))
    rows.sort(key=lambda r: -r[2])
    return b, rows

def race_table():
    out = {}
    for name, p in PATHS.items():
        ta = lognorm(*p["ta"])
        out[name] = {k: float((v < ta).mean()) for k, v in TD_DRAW.items()}
    return out

def prior_sensitivity(profile):
    """Swing each efficacy prior to its 10th and 90th percentile, report range of P(any)."""
    concurrent = [k for k in PATHS if not k.startswith("AP3")]
    def pany(over=None):
        r = run(profile, over)
        return float((1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)).mean())
    base = pany()
    rows = []
    for key in E:
        if key.startswith("m_"): continue
        lo = np.full(N, np.percentile(E[key],10)); hi = np.full(N, np.percentile(E[key],90))
        rows.append((key, pany({key: lo}) - base, pany({key: hi}) - base))
    rows.sort(key=lambda r: -abs(r[1]-r[2]))
    return base, rows[:12]

def pany_typical():
    concurrent = [k for k in PATHS if not k.startswith("AP3")]
    r = run(typical)
    return float((1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)).mean()), float(r["AP3 Trusted vendor app abuse"]["p"].mean())

def calibrate(target_main, target_ap3):
    for key, tgt, idx in (("main", target_main, 0), ("ap3", target_ap3, 1)):
        lo, hi = 0.01, 1.5
        for _ in range(30):
            K[key] = (lo + hi) / 2
            v = pany_typical()[idx]
            if v > tgt: hi = K[key]
            else: lo = K[key]
    return dict(K)

def vendor_outage_hours():
    out = {}
    D = lognorm(96.0, 0.5)  # ConnectWise: suspended Oct 17, phased return from Oct 21
    epa4 = pert(.40,.60,.80); eup3 = pert(.30,.50,.70)
    for pn, prof in PROFILES.items():
        h = D * (1 - epa4*prof["PA4"]) * (1 - eup3*prof["UP3"])
        out[pn] = dict(mean=float(h.mean()), p90=float(np.percentile(h,90)))
    return out

if __name__ == "__main__":
    import copy
    tgt = float(sys.argv[1]) if len(sys.argv) > 1 else 0.20
    print("CALIBRATION K:", calibrate(tgt, 0.25), "typical P_any, AP3:", pany_typical())
    res = summarize()
    print(json.dumps(res, indent=1))
    print("\nRACE P(defender contains before attacker objective):")
    for k, v in race_table().items(): print(" ", k, {a: round(b,3) for a,b in v.items()})
    b, rows = tornado(full, FULL_STRENGTH, ADD)
    print("\nADDENDA marginal value on top of CSSF full (P_any drop, EL drop band2, AP3 p drop):", [round(x,4) if isinstance(x,float) else x for x in b])
    for r in rows: print("  ", r[0], round(r[1],4), round(r[2]), round(r[3],4))
    b, rows = tornado(typical, FULL_STRENGTH, CSSF)
    print("\nCSSF single control lift from Typical (P_any drop, EL drop band2, AP3 p drop):", [round(x,4) for x in b])
    for r in rows[:15]: print("  ", r[0], round(r[1],4), round(r[2]), round(r[3],4))
    base, rows = prior_sensitivity(full)
    print("\nPRIOR sensitivity on CSSF full, base P_any", round(base,4))
    for r in rows: print("  ", r[0], round(r[1],4), round(r[2],4))
    base, rows = prior_sensitivity(typical)
    print("\nPRIOR sensitivity on Typical, base P_any", round(base,4))
    for r in rows[:8]: print("  ", r[0], round(r[1],4), round(r[2],4))
    print("\nVENDOR OUTAGE degraded hours:", json.dumps(vendor_outage_hours()))
    # pessimistic addenda: every addendum prior pinned at its 10th percentile
    pess = {k: np.full(N, np.percentile(v,10)) for k, v in E.items() if any(a.lower() in k for a in ["appsec","extauth","rate","secrets","wlca","cpv","egress","decept","patch48"])}
    concurrent = [k for k in PATHS if not k.startswith("AP3")]
    for label, prof, over in (("plus pessimistic addenda priors", plus, pess),):
        r = run(prof, over)
        pa = float((1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)).mean())
        print(label, "P_any", round(pa,4), "AP3", round(float(r["AP3 Trusted vendor app abuse"]["p"].mean()),4))
    # automation only on top of CSSF full
    auto_only = dict(full); auto_only["AUTOCONTAIN"] = FULL_STRENGTH
    r = run(auto_only)
    print("CSSF full + automated containment only P_any", round(float((1 - np.prod([1 - r[k]["p"] for k in concurrent], axis=0)).mean()),4))
    json.dump(res, open(f"results_{int(tgt*100)}.json","w"), indent=1)
