#!/usr/bin/env python3
"""Write the HTML sources for the PNG images in assets/src.

Usage: python3 scripts/make_assets.py
Then open each file in assets/src in Chrome and save a screenshot at the size in the file name,
or run Chrome headless:  chrome --headless --window-size=1600,640 --force-device-scale-factor=2 --screenshot=hero.png file:///.../assets/src/hero.html
Numbers come from data/cssf-v2.json, so the images stay in step with the data.
"""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "cssf-v2.json").read_text(encoding="utf-8"))
PROJ = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))["projects"]
OUT = ROOT / "assets" / "src"
OUT.mkdir(parents=True, exist_ok=True)
CT = {c["ref"]: c for c in D["controls"]}
TIERCLASS = {"Tier 1": "t1", "Tier 2": "t2", "Tier 3": "t3"}
SHORT = {"GV": "Govern", "ID": "Identities", "DV": "Devices", "NW": "Networks", "DA": "Data", "PE": "People", "PA": "Partners", "UP": "Uptime"}

CSS = """
@font-face{font-family:'Inter Variable';font-weight:100 900;src:url(../../scripts/fonts/inter-latin-wght-normal.woff2) format('woff2')}
@font-face{font-family:'JetBrains Mono Variable';font-weight:100 900;src:url(../../scripts/fonts/jetbrains-mono-latin-wght-normal.woff2) format('woff2')}
:root{--navy:#101830;--steel:#375984;--white:#F8F9FC;--amber:#E6AC2F;--red:#B02A37;--gun:#2C363F;--slate:#6C757D;--ice:#DCE8F5;--line:#d4dbe6}
*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:'Inter Variable',Inter,Arial,sans-serif;color:var(--gun);-webkit-font-smoothing:antialiased}
.mono{font-family:'JetBrains Mono Variable','JetBrains Mono',monospace}
.chip{display:inline-block;font-family:'JetBrains Mono Variable','JetBrains Mono',monospace;font-weight:700;font-size:20px;padding:5px 11px;border-radius:5px;margin:0 6px 8px 0}
.chip.t1{background:var(--amber);color:var(--navy)}
.chip.t2{background:var(--steel);color:#fff}
.chip.t3{background:var(--ice);color:var(--navy)}
.logo{display:flex;align-items:center;gap:14px;font-weight:700;letter-spacing:.18em;font-size:24px}
"""


def page(name, w, h, body, css="", bg="#F8F9FC"):
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}
body{{width:{w}px;height:{h}px;overflow:hidden;background:{bg}}}
{css}</style></head><body>{body}</body></html>"""
    (OUT / f"{name}.html").write_text(html, encoding="utf-8")


LOGO = '<svg width="44" height="44" viewBox="0 0 64 64" fill="none"><circle cx="32" cy="32" r="27" stroke="#F8F9FC" stroke-width="4"/><path d="M32 16 L20 48 M32 16 L44 48 M24.5 39 L39.5 39" stroke="#F8F9FC" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def radar(size, vals, light=False):
    n = len(D["areas"])
    W = size * 1.3
    cx, cy = W / 2, size / 2
    R = size * 0.31
    pt = lambda i, r: (cx + r * math.sin(2 * math.pi * i / n), cy - r * math.cos(2 * math.pi * i / n))
    grid = "#375984" if not light else "#C9D4E3"
    txt = "#DCE8F5" if not light else "#2C363F"
    s = [f'<svg width="{W:.0f}" height="{size}" viewBox="0 0 {W:.0f} {size}">']
    for p in (0.25, 0.5, 0.75, 1.0):
        s.append(f'<polygon points="{" ".join("%.1f,%.1f" % pt(i, R * p) for i in range(n))}" fill="none" stroke="{grid}" stroke-width="2"/>')
    for i in range(n):
        x, y = pt(i, R)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{grid}" stroke-width="2"/>')
    poly = " ".join("%.1f,%.1f" % pt(i, R * v) for i, v in enumerate(vals))
    s.append(f'<polygon points="{poly}" fill="rgba(230,172,47,.30)" stroke="#E6AC2F" stroke-width="5" stroke-linejoin="round"/>')
    for i, v in enumerate(vals):
        x, y = pt(i, R * v)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#E6AC2F"/>')
    for i, a in enumerate(D["areas"]):
        x, y = pt(i, R + size * 0.085)
        anchor = "middle" if abs(x - cx) < 8 else ("start" if x > cx else "end")
        dx = 0 if anchor == "middle" else (10 if anchor == "start" else -10)
        s.append(f'<text x="{x + dx:.1f}" y="{y - 2:.1f}" text-anchor="{anchor}" font-family="JetBrains Mono Variable, monospace" font-weight="700" font-size="{size * 0.05:.0f}" fill="#E6AC2F">{a["code"]}</text>')
        s.append(f'<text x="{x + dx:.1f}" y="{y + size * 0.045:.1f}" text-anchor="{anchor}" font-family="Inter Variable, sans-serif" font-weight="600" font-size="{size * 0.04:.0f}" fill="{txt}">{SHORT[a["code"]]}</text>')
    s.append("</svg>")
    return "".join(s)


def hero(name, w, h, compact=False):
    r = radar(500 if not compact else 420, [0.82, 0.58, 0.7, 0.5, 0.86, 0.4, 0.66, 0.54])
    title = 78 if not compact else 54
    page(name, w, h, f"""
<div class="wrap"><div class="left">
<div class="logo">{LOGO}<span>AETOS ONE</span></div>
<div class="badge mono">CSSF v{D['meta']['version']}</div>
<h1>Common Sense<br>Security Framework</h1>
<p class="sub">Eight areas. {len(D['controls'])} controls. Built to shorten and cheapen business disruption.</p>
<div class="pills"><span>Free to use</span><span>CC BY 4.0</span><span>Self-assessment included</span></div>
</div><div class="right">{r}</div></div><div class="bar"></div>""",
         css=f"""body{{background:radial-gradient(circle at 85% 20%,#1c2c52 0%,#101830 55%)}}
.wrap{{display:flex;justify-content:space-between;align-items:center;height:{h - 8}px;padding:0 {70 if not compact else 60}px}}
.left{{max-width:{800 if not compact else 560}px;color:#F8F9FC}}
.badge{{display:inline-block;margin:{36 if not compact else 22}px 0 18px;padding:7px 16px;border:2px solid var(--amber);color:var(--amber);font-weight:700;font-size:24px;border-radius:5px}}
h1{{margin:0;font-size:{title}px;line-height:1.04;font-weight:700;letter-spacing:-.015em}}
.sub{{margin:{26 if not compact else 18}px 0 {32 if not compact else 22}px;font-size:{34 if not compact else 28}px;line-height:1.3;color:var(--ice);max-width:{720 if not compact else 540}px}}
.pills span{{display:inline-block;margin:0 12px 10px 0;padding:9px 20px;background:rgba(220,232,245,.12);border:1px solid rgba(220,232,245,.35);border-radius:40px;color:#F8F9FC;font-size:{24 if not compact else 20}px;font-weight:600}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:8px;background:var(--amber)}}""", bg="#101830")


def areas():
    cards = []
    for a in D["areas"]:
        chips = "".join(f'<span class="chip {TIERCLASS[CT[r]["tier"]]}">{r}</span>' for r in a["controls"])
        t1 = sum(1 for r in a["controls"] if CT[r]["tier"] == "Tier 1")
        new = '<span class="new">New in v2</span>' if a["code"] == "UP" else ""
        cards.append(f'<div class="card"><div class="top"><span class="code mono">{a["code"]}</span>{new}</div><h3>{a["name"]}</h3><p class="cnt">{len(a["controls"])} controls &middot; {t1} load-bearing</p><div class="chips">{chips}</div></div>')
    n1 = sum(1 for c in D["controls"] if c["tier"] == "Tier 1")
    page("areas", 1600, 1020, f"""
<div class="pad"><h2>Eight areas, {len(D['controls'])} controls, {n1} load-bearing</h2>
<p class="lead">Every control pairs a business question for executives with a technical question for IT. Amber marks Tier 1 controls. A gap in any Tier 1 control caps reported readiness at 60 percent.</p>
<div class="grid">{''.join(cards)}</div>
<div class="legend"><span class="chip t1">Tier 1</span><span>Weight 9 to 10, load-bearing</span><span class="chip t2">Tier 2</span><span>Weight 7 to 8, high contribution</span><span class="chip t3">Tier 3</span><span>Weight 4 to 6, foundational</span></div></div>""",
         css="""
.pad{padding:56px 64px}h2{margin:0;font-size:54px;color:var(--navy);letter-spacing:-.01em}
.lead{margin:14px 0 34px;font-size:27px;line-height:1.4;max-width:1300px;color:#3a4049}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.card{background:#fff;border:1px solid var(--line);border-top:6px solid var(--steel);border-radius:6px;padding:22px 24px;min-height:262px}
.top{display:flex;justify-content:space-between;align-items:center}
.code{background:var(--navy);color:var(--amber);font-weight:700;font-size:26px;padding:5px 13px;border-radius:5px}
.new{background:var(--amber);color:var(--navy);font-weight:700;font-size:20px;padding:4px 12px;border-radius:30px}
h3{margin:16px 0 4px;font-size:29px;color:var(--navy)}
.cnt{margin:0 0 14px;font-size:21px;color:var(--slate)}
.legend{margin-top:30px;display:flex;align-items:center;gap:14px;font-size:22px;color:#3a4049}
.legend .chip{margin:0}.legend span:not(.chip){margin-right:26px}""")


def scoring():
    ver = D["scoring"]["verification"]
    bars = "".join(f'<div class="vrow"><span class="vn">{v["name"]}</span><div class="vt"><div class="vf" style="width:{v["multiplier"] * 100:.0f}%"></div></div><span class="vm mono">{v["multiplier"]:.2f}</span></div>' for v in ver)
    page("scoring", 1600, 860, f"""
<div class="pad"><h2>How a control scores</h2>
<p class="lead">Coverage replaces maturity as the score driver. Verification scales the score. A load-bearing gap caps the total.</p>
<div class="cols">
<div class="col"><h3>Control score</h3>
<div class="formula"><span>Risk weight<small>1 to 10</small></span><b>&times;</b><span>Coverage<small>0 to 100%</small></span><b>&times;</b><span>Verification<small>0.40 to 1.00</small></span></div>
<div class="ex"><b>Worked example, DV1</b><br>EDR on 1,600 of 2,000 endpoints is 80 percent coverage. A console export shows the tool operating, so verification is Evidenced.<div class="calc mono">9 &times; 0.80 &times; 0.70 = 5.04 of 9</div>56 percent of the available points.</div></div>
<div class="col"><h3>Verification tier</h3>{bars}<p class="note">Unmeasured coverage scores zero on purpose. A control with several parts scores at its weakest part.</p></div>
<div class="col"><h3>Floor rule</h3>
<div class="gauge"><div class="raw"><span class="mono">95%</span> raw readiness</div><div class="track"><div class="fill"></div><div class="cap"><span class="mono">60%</span></div></div><div class="rep"><b class="mono">60%</b> reported readiness</div></div>
<p class="note">Any Tier 1 control marked No, below 50 percent coverage, or resting on assertion alone caps reported readiness at 60 percent. Controls do not substitute for one another.</p></div>
</div></div>""",
         css="""
.pad{padding:52px 64px}h2{margin:0;font-size:54px;color:var(--navy)}
.lead{margin:12px 0 34px;font-size:27px;color:#3a4049;max-width:1300px}
.cols{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:34px}
.col{background:#fff;border:1px solid var(--line);border-top:6px solid var(--amber);border-radius:6px;padding:26px 28px;min-height:540px}
h3{margin:0 0 20px;font-size:32px;color:var(--navy)}
.formula{display:flex;align-items:center;gap:12px;margin-bottom:26px}
.formula span{background:var(--navy);color:#fff;border-radius:6px;padding:14px 16px;font-weight:700;font-size:24px;text-align:center}
.formula small{display:block;font-weight:400;color:var(--ice);font-size:18px;margin-top:4px}
.formula b{font-size:34px;color:var(--steel)}
.ex{background:var(--white);border-left:5px solid var(--steel);padding:16px 18px;font-size:23px;line-height:1.45}
.calc{margin:12px 0;font-size:25px;font-weight:700;color:var(--navy)}
.vrow{display:grid;grid-template-columns:230px 1fr 64px;gap:12px;align-items:center;margin:0 0 20px;font-size:22px}
.vt{height:22px;background:var(--ice);border-radius:11px;overflow:hidden}.vf{height:22px;background:var(--steel)}
.vm{font-weight:700;color:var(--navy);text-align:right;font-size:24px}
.note{font-size:23px;line-height:1.45;color:#3a4049;margin-top:26px}
.gauge{margin-top:10px}.raw,.rep{font-size:25px;margin:10px 0}.raw span,.rep b{font-size:40px;color:var(--navy)}
.track{position:relative;height:40px;background:var(--ice);border-radius:8px;margin:16px 0}
.fill{position:absolute;left:0;top:0;bottom:0;width:95%;background:rgba(55,89,132,.35);border-radius:8px}
.cap{position:absolute;left:60%;top:-14px;bottom:-14px;border-left:5px solid var(--red);padding-left:10px;display:flex;align-items:center;color:var(--red);font-weight:700;font-size:26px}""")


def scenarios():
    rows = []
    for s in D["scenarios"]:
        chips = []
        for st in s["chain"]:
            c = CT[st["ref"]]
            kind = st["stage"].split(":")[0]
            chips.append(f'<div class="link"><span class="chip {TIERCLASS[c["tier"]]}">{st["ref"]}</span><small>{kind}</small></div>')
        rows.append(f'<div class="row"><div class="lab"><b class="mono">{s["id"]}</b><span>{s["name"]}</span></div><div class="chain">{"".join(chips)}</div></div>')
    page("scenarios", 1600, 1000, f"""
<div class="pad"><h2>{["Zero","One","Two","Three","Four","Five","Six","Seven","Eight"][len(D["scenarios"])]} loss scenarios, scored at the weakest link</h2>
<p class="lead">A chain is only as closed as its worst control. Each scenario takes the minimum score of its controls, never the average.</p>
{''.join(rows)}
<div class="legend"><span class="chip t1">Tier 1</span><span class="chip t2">Tier 2</span><span class="chip t3">Tier 3</span><span>Reading order: weakest scenario, critical asset gap, then reported readiness.</span></div></div>""",
         css="""
.pad{padding:50px 64px}h2{margin:0;font-size:52px;color:var(--navy)}
.lead{margin:12px 0 26px;font-size:26px;color:#3a4049}
.row{display:grid;grid-template-columns:430px 1fr;gap:20px;align-items:center;background:#fff;border:1px solid var(--line);border-left:6px solid var(--steel);border-radius:6px;padding:14px 22px;margin-bottom:14px;min-height:100px}
.lab{display:flex;gap:14px;align-items:center;font-size:23px;font-weight:600;color:var(--navy);line-height:1.25}.lab b{background:var(--navy);color:var(--amber);padding:6px 12px;border-radius:5px;font-size:26px}
.chain{display:flex;flex-wrap:wrap;gap:2px 4px}.link{text-align:center}.link .chip{margin:0}.link{width:92px}.link .chip{font-size:19px;padding:4px 9px}.link small{display:block;font-size:15px;color:var(--slate);margin-top:1px;white-space:nowrap;overflow:hidden}
.legend{margin-top:20px;display:flex;align-items:center;gap:12px;font-size:23px;color:#3a4049}.legend .chip{margin:0}""")


def projects():
    tiles = []
    for p in PROJ[1:]:
        chips = "".join(f'<span class="chip {TIERCLASS[CT[r]["tier"]]}">{r}</span>' for r in p["controls_primary"])
        sc = sorted({s for r in p["controls_primary"] for s in CT[r]["scenarios"]})
        pills = "".join(f'<span class="sp mono">{s}</span>' for s in sc)
        tiles.append(f'<div class="tile"><div class="num mono">{p["number"]}</div><h3>{p["short"]}</h3><div>{chips}</div><div class="sps">{pills}</div></div>')
    pre = PROJ[0]
    npw = {8: "eight", 9: "nine", 10: "ten"}.get(len(PROJ) - 1, str(len(PROJ) - 1))
    page("projects", 1600, 1040, f"""
<div class="pad"><h2>The {npw} critical projects</h2>
<p class="lead">Each project closes CSSF controls and loss scenarios. None moves forward without a named owner.</p>
<div class="pre"><span class="mono">0</span><b>Prerequisite: {pre['short']}</b><em>GV1 &middot; written authority to shut down systems during an attack</em></div>
<div class="grid">{''.join(tiles)}</div></div>""",
         css="""
.pad{padding:48px 64px}h2{margin:0;font-size:54px;color:var(--navy)}
.lead{margin:12px 0 24px;font-size:26px;color:#3a4049}
.pre{display:flex;align-items:center;gap:20px;background:var(--amber);color:var(--navy);border-radius:8px;padding:18px 26px;margin-bottom:22px;font-size:29px}
.pre span{background:var(--navy);color:var(--amber);font-size:34px;font-weight:700;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.pre em{font-style:normal;font-size:23px;margin-left:auto}
.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}
.tile{background:#fff;border:1px solid var(--line);border-top:6px solid var(--steel);border-radius:6px;padding:18px 18px;min-height:312px}
.num{width:52px;height:52px;border-radius:50%;background:var(--navy);color:#fff;font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center}
h3{margin:14px 0 14px;font-size:24px;line-height:1.2;color:var(--navy);min-height:116px}
.sps{margin-top:6px}.sp{display:inline-block;border:2px solid var(--steel);color:var(--steel);font-weight:700;font-size:19px;padding:2px 9px;border-radius:30px;margin-right:6px}""")


def crosswalk():
    iso_p, iso_s, cis_p, cis_s = set(), set(), set(), set()
    nist = set()
    for c in D["controls"]:
        iso_p |= set(c["iso"]["primary"]); iso_s |= set(c["iso"]["supporting"])
        cis_p |= set(c["cis"]["primary"]); cis_s |= set(c["cis"]["supporting"])
        nist |= set(c["nist"])
    iso_s -= iso_p; cis_s -= cis_p

    def bar(label, total, p, s, sub):
        pw, sw = p / total * 100, s / total * 100
        return f'<div class="b"><div class="bl"><b>{label}</b><span>{sub}</span></div><div class="bt"><div class="bp" style="width:{pw:.1f}%"></div><div class="bs" style="left:{pw:.1f}%;width:{sw:.1f}%"></div></div><div class="bn mono">{p + s} of {total}</div></div>'
    n_total = 106
    page("crosswalk-coverage", 1600, 640, f"""
<div class="pad"><h2>What the {len(D['controls'])} CSSF controls touch</h2>
<p class="lead">Every control maps to NIST CSF 2.0, ISO/IEC 27002:2022, and CIS Controls v8.1. The CSSF focuses on the controls which shorten disruption, so expect gaps.</p>
{bar('NIST CSF 2.0 subcategories', n_total, len(nist), 0, 'workbook crosswalk')}
{bar('ISO/IEC 27002:2022 controls', 93, len(iso_p), len(iso_s), 'primary and supporting')}
{bar('CIS Controls v8.1 Safeguards', 153, len(cis_p), len(cis_s), 'primary and supporting')}
<div class="legend"><i class="k1"></i>Primary<i class="k2"></i>Supporting<i class="k3"></i>Not mapped</div></div>""",
         css="""
.pad{padding:48px 64px}h2{margin:0;font-size:50px;color:var(--navy)}
.lead{margin:10px 0 26px;font-size:25px;color:#3a4049;max-width:1350px}
.b{display:grid;grid-template-columns:460px 1fr 230px;gap:20px;align-items:center;margin-bottom:20px}
.bl b{display:block;font-size:27px;color:var(--navy)}.bl span{font-size:20px;color:var(--slate)}
.bt{position:relative;height:42px;background:var(--ice);border-radius:8px;overflow:hidden}.bp{position:absolute;left:0;top:0;bottom:0;background:var(--navy)}.bs{position:absolute;top:0;bottom:0;background:var(--amber)}
.bn{font-size:28px;font-weight:700;color:var(--navy);text-align:right}
.legend{display:flex;align-items:center;gap:10px;font-size:22px;color:#3a4049;margin-top:6px}.legend i{display:inline-block;width:26px;height:26px;border-radius:5px}.k1{background:var(--navy)}.k2{background:var(--amber)}.k3{background:var(--ice)}.legend i{margin-left:20px}""")


def why():
    tiles = [("$4.99M", "Global average cost of a data breach, up 12 percent", "IBM Cost of a Data Breach Report 2026"),
             ("$11.5M", "Average breach cost in the United States, a record", "IBM Cost of a Data Breach Report 2026"),
             ("247 days", "Mean time to identify and contain a breach", "IBM Cost of a Data Breach Report 2026"),
             ("88.10%", "of ransomware deployed outside business hours", "Sophos Active Adversary Report 2026"),
             ("28%", "of organizations hit by loss or encryption fully recovered their data", "Veeam Data Trust and Resilience Report 2026")]
    h = "".join(f'<div class="t"><div class="v mono">{a}</div><p>{b}</p><small>{c}</small></div>' for a, b, c in tiles)
    page("why-it-matters", 1600, 410, f'<div class="pad"><h2>Why business disruption is the target</h2><div class="row">{h}</div></div>',
         css="""
.pad{padding:40px 56px}h2{margin:0 0 24px;font-size:46px;color:var(--navy)}
.row{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}
.t{background:var(--navy);color:#fff;border-radius:8px;padding:22px 22px 18px;border-bottom:6px solid var(--amber);min-height:258px}
.v{font-size:52px;font-weight:700;color:var(--amber)}p{margin:10px 0 12px;font-size:23px;line-height:1.3;color:var(--ice)}small{font-size:18px;color:#9fb2c8;line-height:1.3;display:block}""")


hero("hero", 1600, 640)
hero("social-preview", 1280, 640, compact=True)
areas(); scoring(); scenarios(); projects(); crosswalk(); why()
(OUT / "README.md").write_text("""# Image sources

These HTML files produce the PNG images in the parent folder. Run `python3 scripts/make_assets.py` to rewrite the files from the data. Open a file in Chrome and capture a screenshot at the page size, or run headless Chrome with `--window-size` set to the page size and `--force-device-scale-factor=2`. Each page references the fonts in `scripts/fonts`.
""", encoding="utf-8")
print("Wrote", len(list(OUT.glob("*.html"))), "image sources.")
