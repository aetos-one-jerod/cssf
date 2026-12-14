import sys
sys.argv=[sys.argv[0]]
SRC2=open("artex_loss_model_retest.py").read()
exec(SRC2.split("out = {}")[0])
T1_21 = TIER1_REV + ["ID3"]
for d in (1.0,0.6,0.3):
    fl = revised(typical, T1_21, FLOOR_STRENGTH, d); fu = revised(typical, CSSF, FULL_STRENGTH, d)
    mf, mu = metrics(fl), metrics(fu)
    print(f"v2.1 floor d={d}: P_any={mf['p_any']:.4f} EL=${mf['el']:,.0f} red={100*(1-mf['el']/62790):.1f}% AP3={mf['ap3']:.4f} race={min(mf['race'].values()):.2f}-{max(mf['race'].values()):.2f}")
    print(f"v2.1 full  d={d}: P_any={mu['p_any']:.4f} EL=${mu['el']:,.0f} red={100*(1-mu['el']/62790):.1f}% AP3={mu['ap3']:.4f}")
exec("#"+SRC2.split("# --- AP6")[1].split('print("\\nAP6')[0])
for label, prof, dd in (("typical", typical, None), ("Dec 1 release full", full, None)):
    pr=dict(prof); pr["PIPE"]=0.10; r=run(pr); print(label, round(float(r['AP6 Web app to pipeline tampering and skimming']['p'].mean()),4))
for d in (1.0,0.6,0.3):
    pr = revised(typical, CSSF, FULL_STRENGTH, d); pr["PIPE"]=max(0.10, FULL_STRENGTH*d)
    r=run(pr); print("v2.1 full AP6 d=",d, round(float(r['AP6 Web app to pipeline tampering and skimming']['p'].mean()),4))
