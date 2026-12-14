"""Re-score the 55 ARTEX behaviors against the December 14, 2026 revised CSSF text,
then score six out-of-sample behaviors reported after the revision was designed."""
import csv, collections, sys
sys.argv = [sys.argv[0]]
exec(open('artex_coverage.py').read().split('def main')[0])
OLD = {r[1]: r for r in ROWS}
# behavior -> (new rating, controls, reason). Only changes listed. Every other row keeps its old rating.
NEW = {
 "Maps permissions of stolen Azure keys, SAS tokens, service principals, Kudu creds": ("F","ID3","Short-lived credentials and network limits on service principals now required"),
 "Tests IAM permissions with dry-run calls": ("F","NW4","Alerts on bursts of permission-testing calls now required"),
 "Fuzzes web paths with 500+ requests": ("P","NW5","Rate limits named for login, search, record endpoints, not general path fuzzing"),
 "Unsigned SAML assertions accepted": ("F","NW5","Authentication bypass testing now required"),
 "Admin passwords hardcoded in single-page app JavaScript": ("F","NW5","Secret scan of shipped JavaScript now required"),
 "Web APIs with no authentication": ("F","NW5","Missing API authentication testing now required"),
 "IDOR, reading other users' records by changing an ID": ("F","NW5","IDOR testing now required"),
 "Authentication bypass on partner or customer login": ("F","NW5, ID1","Authentication bypass testing and external login MFA now required"),
 "SSH keys created, Elastic IPs allocated": ("P","NW4","Control-plane burst alerts named, single key or IP creation may not trip a burst rule"),
 "Credentials added to existing OAuth apps": ("F","ID3","Alerts on app credential additions now required"),
 "Accounts created with an is_admin flag": ("F","NW5","Authorization testing now required"),
 "Command output sent to rotating webhook URLs": ("F","NW4","Outbound allow-list covering webhook services now required"),
 "Tor, SOCKS, compromised relays": ("F","NW4","Outbound allow-list on production servers now required"),
 "Chisel and SoftEther tunnels": ("F","NW4, DV1","Outbound allow-list covering tunneling now required"),
 "Stolen vendor app secret used to sign in to 173 tenants": ("F","ID3, PA2","Network limits on app credentials and dormant consent removal now required"),
 "Client secret found on GitHub, Key Vault read in five minutes": ("F","ID3","Secret scanning and short-lived credentials now required"),
 "Machine-speed intrusion, privileged access in under 3 hours": ("F","UP1","Automated containment and minute-level response now required"),
 "Mailboxes read on compromised mail server": ("P","ID3, PA2","App scope review named, mailbox access volume alerting still absent"),
 "Residential proxies": ("P","ID1, ID4","Bot defense on external logins named, proxy reputation absent"),
}
# Regression: NW5 evidence dropped 'application scan reports' and 'authenticated testing coverage'.
# Injection rows stay Partial: E still names a vulnerability management program, but the evidence no longer asks for scan output.
REGRESS = ["XXE","SSRF","Command injection to remote code execution","Server-side template injection","SQL injection","Anonymous file upload"]
rows2 = []
for r in ROWS:
    ph, b, ctl, rt, why = r
    if b in NEW:
        nr, nc, nw = NEW[b]; rows2.append((ph,b,nc,nr,nw,rt))
    else:
        rows2.append((ph,b,ctl,rt,why,rt))
assert all(k in OLD for k in NEW)
OOS = [
 ("Out of sample","DIVD: full server control 18 minutes after break-in, alert fired at 15 minutes and seen by a person 7 hours later","UP1","F","Automated containment and minute-level targets now required", "P"),
 ("Out of sample","VAPOR PANDA Greece: admin access forged with keys from a 2022 mail server export, VPN key from a 2024 leak","ID3, ID1","F","Rotation, expiry, and short-lived credentials", "F"),
 ("Out of sample","ConnectWise app added itself to the Global Administrator role","ID4, ID3, PA2","F","Privilege change alerts, credential-addition alerts, least-privilege app scopes", "P"),
 ("Out of sample","Huntress: Tomcat web app foothold, skimmer injected into checkout pages and restored by persistence","NW5, DV1","P","No control asks for integrity monitoring of pages and scripts served to customers", "P"),
 ("Out of sample","Huntress: build and deployment pipeline tampered","DV5, ID3","N","DV5 covers vendor agent and firmware changes, ID3 covers secrets in pipelines, nothing covers pipeline integrity", "N"),
 ("Out of sample","Huntress: system logs altered or removed","NW4","P","Central collection named, tamper protection of logs not named", "P"),
 ("Out of sample","European Commission: staff pay, leave, and medical systems disrupted more than 10 days, pay still issued on time","UP2, UP3, UP4","F","Tested recovery, manual workarounds, and dependency maps", "F"),
 ("Out of sample","VPN gateways, old Linux servers, container hosts, and appliances run without EDR and become the chosen targets","DV1, DV4, GV3","P","DV1 counts devices in GV3, appliances and container hosts often fall outside both", "P"),
]
def score(rs, idx):
    c = collections.Counter(r[idx] for r in rs); n = len(rs)
    return c["F"], c["P"], c["N"], (c["F"]+0.5*c["P"])/n
o = score(rows2, 5); nw = score(rows2, 3)
print("ORIGINAL 55: F=%d P=%d N=%d weighted=%.1f%%" % (o[0],o[1],o[2],100*o[3]))
print("REVISED  55: F=%d P=%d N=%d weighted=%.1f%%" % (nw[0],nw[1],nw[2],100*nw[3]))
byp = collections.defaultdict(list)
for r in rows2: byp[r[0]].append(r)
for p, rs in byp.items():
    a, b = score(rs,5), score(rs,3)
    print("  %-22s n=%2d  %.0f%% -> %.0f%%  (N %d -> %d)" % (p, len(rs), 100*a[3], 100*b[3], a[2], b[2]))
oo = score([(x[0],x[1],x[2],x[3],x[4],x[5]) for x in OOS],5); on = score(OOS,3)
print("OUT OF SAMPLE 8: original F=%d P=%d N=%d w=%.0f%% | revised F=%d P=%d N=%d w=%.0f%%" % (oo[0],oo[1],oo[2],100*oo[3],on[0],on[1],on[2],100*on[3]))
print("Still None:", [r[1] for r in rows2 if r[3]=="N"])
with open("coverage_revised.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["phase","behavior","cssf_controls","revised_rating","reason","original_rating"])
    w.writerows(rows2); w.writerows(OOS)
