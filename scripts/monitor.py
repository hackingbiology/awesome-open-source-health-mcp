#!/usr/bin/env python3
"""Refresh stars, licence, last change and latest release from GitHub; add a line to data/history.csv.

It never changes an analysis: when a new release appears, the list says that the analysis is older.
Uses GITHUB_TOKEN if it is set. No AI, no dependency.
"""

import csv
import datetime as dt
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def api(path: str) -> dict | list | None:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "awesome-open-source-health-mcp"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/{path}", headers=headers), timeout=30) as answer:
            return json.load(answer)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def main() -> None:
    path = ROOT / "data/projects.json"
    data, today, rows = json.loads(path.read_text()), dt.date.today().isoformat(), []
    for p in data["projects"]:
        repo = api(f"repos/{p['repo']}")
        if repo is None:
            print(f"GONE {p['repo']}")
            continue
        release = api(f"repos/{p['repo']}/releases/latest")
        tags = [] if release else api(f"repos/{p['repo']}/tags?per_page=1") or []
        version = release["tag_name"] if release else tags[0]["name"] if tags else None
        licence = (repo["license"] or {}).get("spdx_id")
        if licence != p["licence"]:
            print(f"LICENCE {p['repo']}: {p['licence']} -> {licence}")
            p["licence"] = licence
        if version != p["monitor"]["latest_release"]:
            print(f"RELEASE {p['repo']}: {p['monitor']['latest_release']} -> {version}")
        p["monitor"] = {"checked": today, "stars": repo["stargazers_count"], "last_push": repo["pushed_at"][:10],
                        "latest_release": version, "archived": repo["archived"]}
        rows.append([today, p["repo"], repo["stargazers_count"], repo["forks_count"], repo["open_issues_count"], version])
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    history = ROOT / "data/history.csv"
    new = not history.exists()
    with history.open("a", newline="") as handle:
        table = csv.writer(handle)
        if new:
            table.writerow(["date", "repo", "stars", "forks", "open_issues", "latest_release"])
        table.writerows(rows)


if __name__ == "__main__":
    main()
