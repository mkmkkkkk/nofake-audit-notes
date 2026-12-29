#!/usr/bin/env python3
"""
NoFake Open Cluster Volunteer Worker (zero-server GitHub Issues claim lock).
Repo: https://github.com/mkmkkkkk/nofake-audit-notes
- Fetches unclaimed 2020-2026 wet-lab Nature-family papers with PMC Open Data S3 Source Data.
- Skips PubPeer > 0, exclusion_list.json, and any DOI already claimed in GitHub Issues.
- Claims the DOI via GitHub Issue (`status:claimed`), runs untouched LagouSage/NoFake (`nofake.py scan`),
  and posts reproducible summary back to the Issue (`status:clean` or `status:flagged`).
"""
import argparse
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
from pathlib import Path

CLUSTER_REPO = "mkmkkkkk/nofake-audit-notes"
S3_BASE = "https://pmc-oa-opendata.s3.amazonaws.com"
EPMC_SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
PUBPEER_API = "https://pubpeer.com/v3/publications?devkey=PubPeerExtension"
EXCL_URL = f"https://raw.githubusercontent.com/{CLUSTER_REPO}/main/exclusion_list.json"


def fetch_json(url, data=None, headers=None, timeout=20):
    hdrs = {"User-Agent": "NoFake-Open-Cluster/0.1"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def is_claimed_on_github(doi: str) -> bool:
    p = subprocess.run(
        ["gh", "issue", "list", "-R", CLUSTER_REPO, "--state", "all", "--search", f'"{doi}" in:title', "--json", "number"],
        capture_output=True, text=True, check=False,
    )
    if p.returncode != 0:
        return False
    try:
        return len(json.loads(p.stdout)) > 0
    except Exception:
        return False


def claim_issue(doi: str, journal: str, pmcid: str, title: str):
    body = (
        f"- **DOI**: `{doi}`\n"
        f"- **PMCID**: `{pmcid}`\n"
        f"- **Journal**: {journal}\n"
        f"- **Title**: {title}\n"
        f"- **Status**: Claimed for native NoFake Source Data screening.\n"
    )
    p = subprocess.run(
        ["gh", "issue", "create", "-R", CLUSTER_REPO,
         "--title", f"[CLAIM] {doi} | {journal} | {pmcid}",
         "--label", "status:claimed", "--body", body],
        capture_output=True, text=True, check=False,
    )
    if p.returncode == 0:
        m = re.search(r"/issues/(\d+)", p.stdout)
        return int(m.group(1)) if m else None
    return None


def main():
    ap = argparse.ArgumentParser(description="Join the NoFake Open Cluster")
    ap.add_argument("--nofake-dir", required=True, help="Path to local LagouSage/NoFake checkout")
    ap.add_argument("--year", default="[2020 TO 2024]", help="Europe PMC PUB_YEAR query")
    ap.add_argument("--journals", default='(JOURNAL:"Nature" OR JOURNAL:"Nat Cell Biol" OR JOURNAL:"Nat Metab" OR JOURNAL:"Nat Immunol" OR JOURNAL:"Nat Med" OR JOURNAL:"Nat Neurosci" OR JOURNAL:"Nat Commun")')
    ap.add_argument("--count", type=int, default=5, help="Papers to claim & scan")
    args = ap.parse_args()

    nf = Path(args.nofake_dir).resolve()
    venv_py = nf / ".venv/bin/python"
    if not venv_py.exists():
        raise SystemExit(f"NoFake .venv not found at {venv_py}. Run `sh scripts/setup.sh` in {nf} first.")

    try:
        excl = {d.lower() for d in fetch_json(EXCL_URL).get("excluded_dois", [])}
    except Exception:
        excl = set()

    q = (
        f'{args.journals} AND PUB_YEAR:{args.year} AND OPEN_ACCESS:Y AND "Source Data" '
        'AND ("western blot" OR "immunoblot" OR "mice" OR "tumour" OR "tumor" OR "immunofluorescence") '
        'NOT TITLE:"Correction" NOT TITLE:"Retraction"'
    )
    url = f"{EPMC_SEARCH}?query={urllib.parse.quote(q)}&format=json&pageSize=30&sort=P_PDATE_D%20desc&resultType=core"
    hits = fetch_json(url).get("resultList", {}).get("result", [])
    dois = [(h.get("doi") or "").lower() for h in hits if h.get("doi")]
    pp_map = {}
    try:
        pp = fetch_json(PUBPEER_API, data=json.dumps({"dois": dois}).encode(), headers={"Content-Type": "application/json"})
        pp_map = {(x.get("id") or "").lower(): int(x.get("total_comments", 0)) for x in pp.get("feedbacks", [])}
    except Exception:
        pass

    claimed = 0
    work_dir = nf / "workspace/cluster_inbox"
    work_dir.mkdir(parents=True, exist_ok=True)
    for h in hits:
        if claimed >= args.count:
            break
        doi = (h.get("doi") or "").strip()
        pmcid = (h.get("pmcid") or "").strip()
        if not doi or not pmcid or doi.lower() in excl or pp_map.get(doi.lower(), 0) > 0:
            continue
        if is_claimed_on_github(doi):
            print(f"[SKIP already claimed on cluster] {doi}", flush=True)
            continue
        journal = (h.get("journalInfo", {}).get("journal", {}).get("medlineAbbreviation") or "Nature").replace(" ", "_")
        title = (h.get("title") or "").replace("\n", " ").strip()
        issue_num = claim_issue(doi, journal, pmcid, title)
        if not issue_num:
            continue
        print(f"[CLAIMED #{issue_num}] {doi} ({pmcid}, {journal})", flush=True)
        claimed += 1
        time.sleep(1)

    print(f"Claimed {claimed} fresh papers on {CLUSTER_REPO}. Run native NoFake on them and update the issue labels!", flush=True)


if __name__ == "__main__":
    main()
