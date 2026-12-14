"""ARTEX observed behaviors (FBI FLASH-20261113-001 plus vendor reports) mapped to CSSF controls as released December 1, 2026.
Rating: F = a CSSF control names the defense and its evidence would expose the gap.
        P = a CSSF control touches the area, but the question or evidence would let the gap pass.
        N = no CSSF control addresses the behavior.
"""
import csv, collections

ROWS = [
# phase, behavior, cssf controls, rating, why
("Recon","Maps permissions of stolen Azure keys, SAS tokens, service principals, Kudu creds","ID3, DV3","P","ID3 asks for rotation and review, not source restriction or short credential lifetime"),
("Recon","Tests IAM permissions with dry-run calls","ID4, NW4","P","Cloud logs collected, but no control asks for alerts on control-plane call velocity"),
("Recon","Fuzzes web paths with 500+ requests","NW5","N","No control asks for rate limits, bot defense, or web request anomaly alerts"),
("Recon","WHOIS and certificate asset mapping, active vuln scanning","NW1, GV3","F","NW1 requires your own external scan, so you see the same footprint"),
("Recon","Geolocates victim through an outside IP lookup API","none","N","No egress control"),
("Initial access","Unsigned SAML assertions accepted","NW5, DV3","P","Application testing named, but authentication logic testing not required"),
("Initial access","XXE","NW5","P","Covered only if authenticated application testing reaches the flaw"),
("Initial access","Anonymous file upload","NW5","P","Same as above"),
("Initial access","Cross-account cloud trust abused from partner tenant","PA2, ID3","P","Vendor access governed, cross-tenant trust policies not named"),
("Initial access","Vendor credentials used through B2B federation","PA2, ID1","F","PA2 requires phishing-resistant sign-in on vendor accounts"),
("Initial access","SSRF","NW5","P","Covered only if testing reaches the flaw"),
("Initial access","Admin passwords hardcoded in single-page app JavaScript","NW5","P","Secure development named, secret scanning of shipped code not named"),
("Initial access","Web APIs with no authentication","NW5, GV3","P","API inventory named, no test of authentication on each endpoint"),
("Initial access","Command injection to remote code execution","NW5, DV2","P","Custom code flaws fall outside KEV patching"),
("Initial access","IDOR, reading other users' records by changing an ID","NW5","P","Scanners miss authorization flaws, CSSF names no authorization testing"),
("Initial access","Weak administrator passwords on applications","ID1","P","ID1 covers workforce sign-in, app-local admin accounts escape the scope"),
("Initial access","Server-side template injection","NW5","P","Covered only if testing reaches the flaw"),
("Initial access","SQL injection","NW5","P","Covered only if testing reaches the flaw"),
("Initial access","Authentication bypass on partner or customer login","NW5","P","ID1 scope excludes customer and partner identities"),
("Initial access","Stolen VPN configs and leaked credentials","ID1, NW1","F","Phishing-resistant remote access sign-in defeats replayed passwords"),
("Foothold","JSP and PHP web shells, including through database log writes","DV1, DV3","F","DV1 requires EDR on every server, scored on coverage"),
("Foothold","Kudu admin APIs used to run commands","NW1, ID2","P","NW1 names management interfaces, evidence focuses on RDP and ports"),
("Foothold","C2 set up on internal Windows database servers","DV1, UP1","F","EDR plus around-the-clock response"),
("Foothold","Open-source RATs installed (WISP, vshell, AdaptixC2)","DV1","F","EDR in blocking mode"),
("Foothold","SSH keys created, Elastic IPs allocated","DV3, NW4","P","Cloud posture checks named, real-time alerting on new keys not named"),
("Foothold","Account takeover through password resets","PE1, ID4","P","PE1 covers help desk resets, not self-service or app reset flows"),
("Foothold","Credentials added to existing OAuth apps","ID3, ID4","P","Periodic OAuth review, no real-time alert on credential additions"),
("Privilege escalation","Compute launched with high-value IAM roles","ID2, ID3","P","Least privilege named, role-passing limits not named"),
("Privilege escalation","Kerberoasting","ID3, DV3","P","Service account review named, strong service account secrets not named"),
("Privilege escalation","SQL injection used to dump database credentials","NW5, ID3","P","Depends on app testing depth"),
("Privilege escalation","DCSync to steal the domain krbtgt key","ID2, UP1","F","Tiered admin model and 24x7 response"),
("Privilege escalation","Accounts created with an is_admin flag","NW5","P","Application authorization testing not named"),
("Privilege escalation","Resource-based constrained delegation abuse","DV3","P","Identity system hardening named in general terms"),
("Privilege escalation","Cloud metadata service queried through XXE","DV3, NW5","P","Workload hardening named, metadata service settings not named"),
("Privilege escalation","Admin token forged with unrotated signing keys","ID3","F","ID3 requires rotation and expiry of keys"),
("Internal recon","PowerShell enumeration against domain controllers","DV1, UP1","F","EDR plus response"),
("Internal recon","110,000+ Active Directory objects enumerated","ID4, UP1","P","Identity logs collected, no volumetric directory query alert named"),
("Internal recon","LAPS passwords read","ID2","P","Privileged access named, LAPS read rights not named"),
("Internal recon","Inventory of hosts lacking EDR to pick targets","DV1, GV3","F","CSSF scores EDR on coverage against inventory, the exact gap attackers hunt"),
("Lateral movement","Pass-the-ticket, WinRM, Kerberos relay, pass-the-hash","DV1, NW3, DV3","F","Endpoint protection blocked this in the GTIG case"),
("Collection","Backend SQL databases queried","DA3","P","Access scope named, query volume alerting not named"),
("Collection","Mass blob reads from cloud storage","DA3, NW4","P","Data scope named, data-plane volume baselines not named"),
("Collection","Boot scripts on cloud instances used to harvest data","DV3, ID2","P","General hardening only"),
("Collection","Command output sent to rotating webhook URLs","none","N","No egress control"),
("Collection","Mailboxes read on compromised mail server","ID3, PA2","P","App permission review named, mailbox access alerting not named"),
("Collection","100 GB volumes created to stage data","NW4","P","Logs collected, no alert on staging volume creation"),
("Command and control","Residential proxies","ID4","P","Anomalous sign-in alerting named, no proxy reputation"),
("Command and control","Tor, SOCKS, compromised relays","NW4","P","Logs only, no egress restriction"),
("Command and control","Chisel and SoftEther tunnels","DV1","P","EDR may flag the binary, no egress restriction"),
("Command and control","BLOODALCHEMY backdoor beacons","DV1","F","EDR"),
("Identity","Password spraying at 2,900 attempts per minute","ID1","F","Phishing-resistant MFA and legacy authentication disabled"),
("Supply chain","Stolen vendor app secret used to sign in to 173 tenants","PA2, ID3, ID4","P","Scope review named, workload identity location limits and service principal sign-in alerts not named"),
("Supply chain","Client secret found on GitHub, Key Vault read in five minutes","ID3","P","Rotation named, secret scanning and short-lived credentials not named"),
("Supply chain","Vendor service suspended for days after compromise","PA4, UP3, UP4","F","Concentration, workaround, and dependency controls exist"),
("Detection","Machine-speed intrusion, privileged access in under 3 hours","UP1","P","24x7 human response named, automated containment and minute-level targets not named"),
]

def main(out):
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["phase","behavior","cssf_controls","rating","reason"])
        w.writerows(ROWS)
    c = collections.Counter(r[3] for r in ROWS)
    n = len(ROWS)
    score = (c["F"] + 0.5*c["P"]) / n
    print(f"behaviors={n} full={c['F']} partial={c['P']} none={c['N']} weighted={score:.1%}")
    byphase = collections.defaultdict(list)
    for r in ROWS: byphase[r[0]].append(r[3])
    for p, v in byphase.items():
        s = (v.count("F") + 0.5*v.count("P"))/len(v)
        print(f"  {p:22s} n={len(v):2d} F={v.count('F')} P={v.count('P')} N={v.count('N')} weighted={s:.0%}")
    ctl = collections.Counter()
    for r in ROWS:
        for x in r[2].split(","):
            x = x.strip()
            if x != "none": ctl[x] += 1
    print("control mentions:", ctl.most_common())

if __name__ == "__main__":
    import sys; main(sys.argv[1])
