"""Second rater for the CSSF ARTEX coverage test.

Method differs from rater 1 on purpose. Rater 1 judged each behavior against hand-picked controls.
Rater 2 is a rule-based reader: for each behavior, the defense comes from vendor guidance
(Microsoft, Mandiant, Zscaler, Huntress), written as two pattern sets before reading rater 1's results:
  FULL    = a named defense mechanism able to stop or expose this exact behavior
  PARTIAL = the general area the behavior falls in
Every control's technical question plus evidence text is searched, with no control mapping supplied.
Full if any control matches a FULL pattern, Partial if any matches a PARTIAL pattern, else None.
Usage: python3 rater2.py <cssf-v2.json> <rater1.csv> <out.csv>
"""
import json, re, csv, sys, collections

D = json.load(open(sys.argv[1]))
TEXT = {c["ref"]: (c["scope"] + " | " + c["technical_question"] + " | " + c["evidence"]).lower() for c in D["controls"]}

R = [
# behavior (must match rater 1 wording), FULL patterns, PARTIAL patterns
("Maps permissions of stolen Azure keys, SAS tokens, service principals, Kudu creds", [r"short-lived credential", r"service principals? .*(network|location)|restrict service principals"], [r"api keys|machine account|service account"]),
("Tests IAM permissions with dry-run calls", [r"permission-testing|control-plane .*alert|management api .*alert"], [r"cloud .*log|central log"]),
("Fuzzes web paths with 500+ requests", [r"web application firewall|bot defense on .*application|request rate .*(all|every) endpoint"], [r"rate limit"]),
("WHOIS and certificate asset mapping, active vuln scanning", [r"external (attack surface )?scan"], [r"inventory"]),
("Geolocates victim through an outside IP lookup API", [r"$^"], [r"$^"]),
("Unsigned SAML assertions accepted", [r"authentication bypass|saml"], [r"authenticated testing|vulnerability management"]),
("XXE", [r"application scan|dynamic application|xxe|injection"], [r"vulnerability management program"]),
("Anonymous file upload", [r"application scan|file upload"], [r"vulnerability management program"]),
("Cross-account cloud trust abused from partner tenant", [r"cross-tenant|cross-account|external tenant trust"], [r"vendor access|service principal"]),
("Vendor credentials used through B2B federation", [r"phishing-resistant .*vendor|vendor accounts?.*phishing-resistant|authentication method on vendor accounts"], [r"vendor access"]),
("SSRF", [r"application scan|ssrf|server-side request"], [r"vulnerability management program"]),
("Admin passwords hardcoded in single-page app JavaScript", [r"secret scan[^.]*javascript|shipped javascript"], [r"secure development|secret"]),
("Web APIs with no authentication", [r"missing api authentication|api authentication"], [r"api inventory|apis?\b"]),
("Command injection to remote code execution", [r"application scan|injection"], [r"vulnerability management program"]),
("IDOR, reading other users' records by changing an ID", [r"\bidor\b|authorization testing"], [r"vulnerability management program"]),
("Weak administrator passwords on applications", [r"application (admin|local) accounts?|all application admin"], [r"administrative access|phishing-resistant"]),
("Server-side template injection", [r"application scan|injection"], [r"vulnerability management program"]),
("SQL injection", [r"application scan|sql injection|injection"], [r"vulnerability management program"]),
("Authentication bypass on partner or customer login", [r"authentication bypass", r"(customer|partner|broker) logins? .*mfa"], [r"login|authentication"]),
("Stolen VPN configs and leaked credentials", [r"phishing-resistant authentication .*remote access|remote access.*phishing-resistant"], [r"remote access"]),
("JSP and PHP web shells, including through database log writes", [r"endpoint detection and response on every .*server"], [r"hardening"]),
("Kudu admin APIs used to run commands", [r"kudu|scm|publishing credential|admin(istrative)? apis? .*trusted network"], [r"management interfaces"]),
("C2 set up on internal Windows database servers", [r"endpoint detection and response on every .*server"], [r"detection"]),
("Open-source RATs installed (WISP, vshell, AdaptixC2)", [r"endpoint detection and response on every"], [r"detection"]),
("SSH keys created, Elastic IPs allocated", [r"alert on .*(key|ip) (creation|allocation)|new (ssh )?keys"], [r"control-plane|cloud security posture"]),
("Account takeover through password resets", [r"(self-service|password) reset .*(re-?authentication|verification)"], [r"identity verification procedure|reset"]),
("Credentials added to existing OAuth apps", [r"alert on credential additions|app credential additions"], [r"oauth"]),
("Compute launched with high-value IAM roles", [r"passrole|role-passing"], [r"least privilege|privileged"]),
("Kerberoasting", [r"kerberoast|service account (password|secret) (length|strength)|managed service account"], [r"service account"]),
("SQL injection used to dump database credentials", [r"application scan|injection"], [r"vulnerability management program|service account"]),
("DCSync to steal the domain krbtgt key", [r"tiered admin model"], [r"privileged"]),
("Accounts created with an is_admin flag", [r"authorization testing|\bidor\b"], [r"vulnerability management program"]),
("Resource-based constrained delegation abuse", [r"constrained delegation|kerberos delegation"], [r"identity systems"]),
("Cloud metadata service queried through XXE", [r"metadata service|imds"], [r"cloud workloads"]),
("Admin token forged with unrotated signing keys", [r"rotat"], [r"keys"]),
("PowerShell enumeration against domain controllers", [r"endpoint detection and response on every"], [r"detection"]),
("110,000+ Active Directory objects enumerated", [r"directory (query|enumeration) (volume|alert)"], [r"identity .*logs|anomalous"]),
("LAPS passwords read", [r"\blaps\b"], [r"privileged access"]),
("Inventory of hosts lacking EDR to pick targets", [r"coverage as agents deployed divided by"], [r"endpoint detection"]),
("Pass-the-ticket, WinRM, Kerberos relay, pass-the-hash", [r"endpoint detection and response on every"], [r"segment"]),
("Backend SQL databases queried", [r"query volume|records-per-session"], [r"least-privilege|sensitive data"]),
("Mass blob reads from cloud storage", [r"data-plane|storage (read|access) (volume|baseline)"], [r"sensitive data|cloud data"]),
("Boot scripts on cloud instances used to harvest data", [r"startup script|user data script"], [r"cloud workloads"]),
("Command output sent to rotating webhook URLs", [r"outbound allow-list[^.]*webhook|restrict outbound traffic"], [r"log"]),
("Mailboxes read on compromised mail server", [r"mailbox (access|read) (volume|alert)"], [r"oauth|app scope|tenant-wide permissions"]),
("100 GB volumes created to stage data", [r"volume creation|bursts of cloud management"], [r"cloud .*log"]),
("Residential proxies", [r"proxy reputation|residential prox"], [r"anomalous sign in|bot defense"]),
("Tor, SOCKS, compromised relays", [r"restrict outbound traffic|outbound allow-list"], [r"log"]),
("Chisel and SoftEther tunnels", [r"outbound allow-list[^.]*tunnel|restrict outbound traffic"], [r"endpoint detection"]),
("BLOODALCHEMY backdoor beacons", [r"endpoint detection and response on every"], [r"detection"]),
("Password spraying at 2,900 attempts per minute", [r"phishing-resistant authentication"], [r"authentication"]),
("Stolen vendor app secret used to sign in to 173 tenants", [r"(app credentials|service principals) to expected networks|restrict service principals"], [r"oauth|vendor access"]),
("Client secret found on GitHub, Key Vault read in five minutes", [r"scan code, images, and pipelines|secret scanning"], [r"rotat"]),
("Vendor service suspended for days after compromise", [r"single points? of failure|fallback or exit plan"], [r"vendor"]),
("Machine-speed intrusion, privileged access in under 3 hours", [r"automated containment"], [r"around the clock|outside business hours"]),
# out of sample
("DIVD: full server control 18 minutes after break-in, alert fired at 15 minutes and seen by a person 7 hours later", [r"automated containment"], [r"outside business hours"]),
("VAPOR PANDA Greece: admin access forged with keys from a 2022 mail server export, VPN key from a 2024 leak", [r"rotat[^.]*expir|short-lived"], [r"keys"]),
("ConnectWise app added itself to the Global Administrator role", [r"alert on anomalous sign in and privilege change|privilege change"], [r"oauth"]),
("Huntress: Tomcat web app foothold, skimmer injected into checkout pages and restored by persistence", [r"script integrity|page integrity|integrity monitoring of (pages|scripts)"], [r"application"]),
("Huntress: build and deployment pipeline tampered", [r"(build|deployment) pipeline integrity|pipeline (integrity|tamper)|signed builds?"], [r"pipelines"]),
("Huntress: system logs altered or removed", [r"tamper-protect|immutable log|log integrity"], [r"central log"]),
("European Commission: staff pay, leave, and medical systems disrupted more than 10 days, pay still issued on time", [r"manual or degraded-mode"], [r"recovery"]),
("VPN gateways, old Linux servers, container hosts, and appliances run without EDR and become the chosen targets", [r"network discovery|reconcil[^.]*discovery"], [r"endpoint detection"]),
]

def rate(text_by_ref):
    out = {}
    for b, full, part in R:
        hitf = [k for k, t in text_by_ref.items() if any(re.search(p, t) for p in full)]
        hitp = [k for k, t in text_by_ref.items() if any(re.search(p, t) for p in part)]
        out[b] = ("F", hitf) if hitf else (("P", hitp) if hitp else ("N", []))
    return out

def kappa(a, b):
    cats = ["F", "P", "N"]; n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return po, (po - pe) / (1 - pe) if pe < 1 else 1.0

def weighted_kappa(a, b):
    idx = {"N": 0, "P": 1, "F": 2}; n = len(a); k = 3
    w = [[1 - abs(i - j) / (k - 1) for j in range(k)] for i in range(k)]
    O = [[0]*k for _ in range(k)]
    for x, y in zip(a, b): O[idx[x]][idx[y]] += 1
    ra = [sum(O[i]) for i in range(k)]; cb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    po = sum(w[i][j]*O[i][j] for i in range(k) for j in range(k)) / n
    pe = sum(w[i][j]*ra[i]*cb[j] for i in range(k) for j in range(k)) / n**2
    return (po - pe) / (1 - pe)

if __name__ == "__main__":
    r2 = rate(TEXT)
    r1 = {row["behavior"]: row["revised_rating"] for row in csv.DictReader(open(sys.argv[2]))}
    keys = [b for b, _, _ in R]
    missing = [k for k in keys if k not in r1]
    assert not missing, missing
    a = [r1[k] for k in keys]; b = [r2[k][0] for k in keys]
    po, k = kappa(a, b)
    print(f"behaviors={len(keys)} agreement={po:.3f} kappa={k:.3f} weighted_kappa={weighted_kappa(a,b):.3f}")
    c1, c2 = collections.Counter(a), collections.Counter(b)
    w = lambda c, n: (c['F'] + 0.5*c['P'])/n
    print("rater1", dict(c1), f"weighted={w(c1,len(a)):.3f}", "| rater2", dict(c2), f"weighted={w(c2,len(b)):.3f}")
    ins = keys[:55]
    print("in-sample weighted r1=%.3f r2=%.3f" % (w(collections.Counter(a[:55]),55), w(collections.Counter(b[:55]),55)))
    print("out-of-sample weighted r1=%.3f r2=%.3f" % (w(collections.Counter(a[55:]),len(a)-55), w(collections.Counter(b[55:]),len(b)-55)))
    dis = [(k, r1[k], r2[k][0], r2[k][1][:4]) for k in keys if r1[k] != r2[k][0]]
    print("disagreements:", len(dis))
    for d in dis: print("  ", d)
    with open(sys.argv[3], "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["behavior", "rater1", "rater2", "rater2_matched_controls"])
        for k in keys: wr.writerow([k, r1[k], r2[k][0], " ".join(r2[k][1])])
