#!/usr/bin/env python3
"""Write README.md, projects/*.md and data/comparison.csv from data/projects.json. No dependency."""

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = {"yes": "●", "partial": "◐", "not_found": "·"}
CATEGORIES = {
    "records": ("Personal health records", "Labs, medicines, supplements, documents in one place."),
    "nutrition": ("Nutrition", "Food logs and food data."),
    "training": ("Training", "Workouts and routines."),
    "devices": ("Phones and wearables", "Data that devices collect."),
    "reference": ("Reference data and evidence", "Terms, literature, labels."),
    "standards": ("Health data standards", "FHIR and safety layers."),
    "testing": ("Testing health assistants", "Made-up patients and questions."),
}
GROUPS = {
    "What it covers": ["labs", "lab_files", "clinical_records", "medicines", "supplements", "nutrition", "body", "wearables",
                       "workouts", "genome", "symptoms", "due_plan", "trends", "reference"],
    "How an assistant works with it": ["write", "confirm", "correct", "cards", "skills", "stdio", "http", "oauth", "hosted", "self_host", "export"],
}


def load() -> dict:
    data = json.loads((ROOT / "data/projects.json").read_text())
    keys = {f["key"] for f in data["features"]}
    assert keys == {k for group in GROUPS.values() for k in group}, "features and groups differ"
    seen = set()
    for p in data["projects"]:
        assert set(p["features"]) == keys, f"{p['id']}: features"
        assert set(p["features"].values()) <= set(MARK), f"{p['id']}: values"
        assert p["category"] in CATEGORIES and p["id"] not in seen and p["analysis"]["commit"], p["id"]
        seen.add(p["id"])
    return data


def stale(p: dict) -> bool:
    return bool(p["monitor"]["latest_release"]) and p["monitor"]["latest_release"] != p["analysis"]["version"]


def readme(data: dict) -> str:
    projects = data["projects"]
    labels = {f["key"]: f["label"] for f in data["features"]}
    out = [(ROOT / "scripts/intro.md").read_text().replace("{count}", str(len(projects))).rstrip(), ""]
    for key, (title, words) in CATEGORIES.items():
        out += [f"## {title}", "", words, ""]
        for p in sorted((p for p in projects if p["category"] == key), key=lambda p: -p["monitor"]["stars"]):
            note = " **New release since the analysis.**" if stale(p) else ""
            out.append(f"- [{p['repo']}]({p['url']}) - {p['summary']} `{p['licence']}` · {p['monitor']['stars']} stars · "
                       f"[analysis](projects/{p['id']}.md).{note}")
        out.append("")
    out += ["## Who has what", "", "● yes · ◐ in part or not clear · `·` not found, which does not mean missing. "
            "The same data are in [projects.json](data/projects.json) and [comparison.csv](data/comparison.csv).", ""]
    for name, keys in GROUPS.items():
        out += [f"### {name}", "", "| Project | " + " | ".join(labels[k] for k in keys) + " |", "|---" + "|:-:" * len(keys) + "|"]
        out += [f"| [{p['id']}](projects/{p['id']}.md) | " + " | ".join(MARK[p["features"][k]] for k in keys) + " |" for p in projects]
        out.append("")
    out += ["What each column means: see `features` in [projects.json](data/projects.json).", "", (ROOT / "scripts/outro.md").read_text().rstrip(), ""]
    return "\n".join(out)


def project(p: dict, data: dict) -> str:
    a, m, t = p["analysis"], p["monitor"], p["mcp_tools"]
    names = {f["key"]: f for f in data["features"]}
    lines = [f"# {p['repo']}", "", p["summary"], "",
             f"- Code: {p['url']}", f"- Licence: {p['licence']}", f"- Main language: {p['language']}",
             f"- **Analysed version: {a['version'] or 'no release'}, commit `{a['commit']}` of {a['commit_date']}**, read on {a['date']}",
             f"- Method: {a['method']}", f"- On {m['checked']}: {m['stars']} stars, last change {m['last_push']}, latest release {m['latest_release'] or 'none'}", ""]
    if stale(p):
        lines += ["> A newer release exists. This analysis may be out of date.", ""]
    lines += ["## What a person can do", "", *(f"- {x}" for x in p["person_can"]), "", "## Limits", "", *(f"- {x}" for x in p["limits"]), "",
              "## Functions", "", "| Function | Found | Meaning |", "|---|:-:|---|"]
    lines += [f"| {names[k]['label']} | {MARK[v]} | {names[k]['meaning']} |" for k, v in p["features"].items()]
    lines += ["", "● yes · ◐ in part or not clear · `·` not found, which does not mean missing", "", "## MCP tools", ""]
    lines.append(f"{t['count']} tools." if t["count"] else "Number not determined.")
    if t["names"]:
        lines += ["", "" if t.get("names_complete") else "Names found in the code, list not complete:", " ".join(f"`{n}`" for n in t["names"])]
    return "\n".join(lines) + "\n"


def main() -> None:
    data = load()
    files = {ROOT / "README.md": readme(data)}
    files |= {ROOT / f"projects/{p['id']}.md": project(p, data) for p in data["projects"]}
    if "--check" in sys.argv:
        old = [str(f.relative_to(ROOT)) for f, body in files.items() if not f.exists() or f.read_text() != body]
        sys.exit(f"Run scripts/render.py: {', '.join(old)}" if old else 0)
    for f in (ROOT / "projects").glob("*.md"):
        f.unlink()
    for f, body in files.items():
        f.write_text(body)
    keys = [f["key"] for f in data["features"]]
    with (ROOT / "data/comparison.csv").open("w", newline="") as handle:
        table = csv.writer(handle)
        table.writerow(["id", "repo", "category", "licence", "analysed_version", "analysed_commit", "stars", "mcp_tools", *keys])
        for p in data["projects"]:
            table.writerow([p["id"], p["repo"], p["category"], p["licence"], p["analysis"]["version"], p["analysis"]["commit"],
                            p["monitor"]["stars"], p["mcp_tools"]["count"], *(p["features"][k] for k in keys)])
    print(f"{len(data['projects'])} projects written")


if __name__ == "__main__":
    main()
