"""Refresh the public project report with Python 3.11+ and no credentials."""
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
import time
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

OWNER = "Abdulbosit1215"
PROJECTS = {
    "VibeStudio": "VibeStudio",
    "COSMONOVA": "cosmonova-construction-review",
    "Hybrid SVG Video": "Hybrid-SVG-VIDEO",
}
PACKAGES = ("vibestudio-mcp", "hybrid-svg-video")
OUT = Path(__file__).resolve().parents[1] / "activity"
DAY = timedelta(days=1)


def read(url):
    """Only read public endpoints. A failed run leaves the previous report in place."""
    request = Request(url, headers={"User-Agent": f"{OWNER}-public-report"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=20) as response:
                return json.load(response)
        except (URLError, TimeoutError, json.JSONDecodeError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def period(today):
    # Exclude the current, incomplete UTC week.
    monday = today - today.weekday() * DAY
    return [monday - n * 7 * DAY for n in (4, 3, 2, 1)], monday - DAY


def counts(repo, first, end):
    totals = [0] * 4
    seen = set()
    page = 1
    while True:
        query = urlencode({
            "author": OWNER, "per_page": 100, "page": page,
            "since": f"{first - DAY}T23:59:59Z", "until": f"{end + DAY}T00:00:00Z",
        })
        commits = read(f"https://api.github.com/repos/{OWNER}/{repo}/commits?{query}")
        if not isinstance(commits, list):
            raise ValueError(f"Missing commit history for {repo}")
        for commit in commits:
            sha = commit["sha"]
            date = datetime.fromisoformat(commit["commit"]["committer"]["date"]).astimezone(timezone.utc).date()
            if first <= date <= end and sha not in seen:
                totals[(date - first).days // 7] += 1
            seen.add(sha)
        if len(commits) < 100:
            return totals
        page += 1


def package_info(name, start, end):
    url = f"https://api.npmjs.org/downloads/point/{start}:{end}/{name}"
    report = read(url)
    latest = read(f"https://registry.npmjs.org/{name}/latest")
    if (report["package"], report["start"], report["end"]) != (name, str(start), str(end)):
        raise ValueError(f"Unexpected npm report for {name}")
    number, version = report["downloads"], latest["version"]
    if type(number) is not int or number < 0:
        raise ValueError(f"Invalid download count for {name}")
    if latest["name"] != name or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError(f"Unexpected release for {name}")
    return version, number, url


def short(d):
    return f"{d.day} {d:%b}"


def chart(weeks, end, activity, packages):
    interval = f"{short(weeks[-1])} – {short(end)} {end.year}"
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 440" width="660" height="440" role="img" aria-labelledby="title desc">',
        '<title id="title">Recent project activity</title>',
        '<desc id="desc">My commits by week and weekly package downloads. See the linked tables for the counts and sources.</desc>',
        '<rect width="660" height="440" fill="#0d1628" rx="12"/>',
        '<g font-family="Segoe UI,Arial,sans-serif">',
    ]

    def label(x, y, content, size=22, color="#f2f6ff", weight=500, anchor="start"):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                     f'font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>')

    muted = "#b9cce7"
    label(24, 40, "My commits", 27, weight=700)
    label(636, 39, "Weeks starting Monday", 21, muted, anchor="end")
    for i, week in enumerate(weeks):
        label(265 + 106*i, 81, short(week), 21, muted, anchor="middle")
    for row, (name, totals) in enumerate(activity.items()):
        y = 94 + 48*row
        label(24, y+28, name, weight=600)
        for i, number in enumerate(totals):
            x = 265 + 106*i
            shade = ("#192841", "#254776", "#32639c", "#8dc7ff", "#ffc17a")[
                sum(number >= threshold for threshold in (1, 3, 8, 16))]
            lines.append(f'<rect x="{x-48}" y="{y}" width="96" height="41" rx="6" fill="{shade}"/>')
            ink = "#0d1628" if number >= 8 else "#eef5ff" if number else "#92a9ca"
            label(x, y+28, str(number), 22, ink, 600 if number else 400, "middle")
    lines.append('<path d="M24 255H636" stroke="#364865" stroke-width="1.5"/>')
    label(24, 295, "npm downloads", 27, weight=700)
    label(636, 294, interval, 21, muted, anchor="end")
    for x, text, anchor in [(24, "Package", "start"), (393, "Latest", "middle"), (636, "All versions", "end")]:
        label(x, 331, text, 20, muted, anchor=anchor)
    for i, (name, (version, downloads, _)) in enumerate(packages.items()):
        y = 372 + i*40
        label(24, y, name, weight=600)
        label(393, y, f"v{version}", 22, "#93c6ff", 600, "middle")
        label(636, y, f"{downloads:,}", 24, "#ffc17a", 700, "end")
    lines.append('</g></svg>')
    return "\n".join(lines) + "\n"


def report(today, weeks, end, activity, packages):
    lines = [
        "# Project activity", "",
        f"Updated {today} UTC · [Back to my profile](https://github.com/{OWNER})", "",
        "## My commits", "",
        "I count commits GitHub attributes to my account on each project's default branch. "
        "Each column covers a full Monday through Sunday by commit date in UTC.", "",
        "| Repository | " + " | ".join(str(d) for d in weeks) + " |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for name, totals in activity.items():
        url = f"https://github.com/{OWNER}/{PROJECTS[name]}/commits?author={OWNER}"
        lines.append(f"| [{name}]({url}) | " + " | ".join(map(str, totals)) + " |")
    lines.extend([
        "", "## Package releases and downloads", "",
        f"The version is the latest on npm as of {today}. Download counts cover all versions from "
        f"{weeks[-1]} through {end}, including repeat downloads and automated installs.", "",
        "| Package | Latest release | Weekly downloads |",
        "| --- | --- | ---: |",
    ])
    for name, (version, number, url) in packages.items():
        lines.append(f"| {name} | [v{version}](https://www.npmjs.com/package/{name}/v/{version}) | [{number:,}]({url}) |")
    lines.extend([
        "", "## Project milestones", "",
        f"- [VibeStudio v0.5.6](https://github.com/{OWNER}/VibeStudio/releases/tag/v0.5.6) refreshes styles when the preview changes size.",
        "- [COSMONOVA](https://frontend-amber-beta-80.vercel.app/) maps 1,985 sites and compares imagery at four locations.",
        f"- [Hybrid SVG Video](https://github.com/{OWNER}/Hybrid-SVG-VIDEO#benchmarks) compares native rendering and frame interpolation on the same scene.",
        "", "[Update script](../scripts/weekly.py) · [Weekly workflow](../.github/workflows/weekly.yml)", "",
    ])
    return "\n".join(lines)


def public_log(today, start, end, packages):
    events = []
    for name, repo in PROJECTS.items():
        base = f"https://api.github.com/repos/{OWNER}/{repo}"
        releases = read(base + "/releases?per_page=5")
        latest = next((r for r in releases if not r["draft"] and not r["prerelease"]), None)
        if latest:
            tag = latest["tag_name"]
            if not re.fullmatch(r"[a-zA-Z0-9_.+-]+", tag):
                continue
            day = latest["published_at"][:10]
            path = f"{repo}/releases/tag/{tag}"
            en, uz = f"{name} {tag} released", f"{name} {tag} chiqdi"
        elif name == "COSMONOVA":
            day, path = "2026-12-24", f"{repo}/pull/1"
            en, uz = "COSMONOVA opened the map of 1,985 sites", "COSMONOVA 1 985 nuqtali xaritani ochdi"
        else:
            day, path = "2026-12-13", f"{repo}#benchmarks"
            en, uz = "Hybrid SVG Video compared two rendering methods", "Hybrid SVG Video ikki usulni solishtirdi"
        events.append(dict(date=day, path=path, en=en, uz=uz))
    events.sort(key=lambda row: row["date"], reverse=True)
    return dict(checked=str(today), start=str(start), end=str(end), events=events,
                packages=[dict(name=k, version=v[0], count=v[1]) for k,v in packages.items()])


def main():
    today = datetime.now(timezone.utc).date()
    weeks, end = period(today)
    activity = {name: counts(repo, weeks[0], end) for name, repo in PROJECTS.items()}
    packages = {name: package_info(name, weeks[-1], end) for name in PACKAGES}
    svg = chart(weeks, end, activity, packages)
    md = report(today, weeks, end, activity, packages)
    data = public_log(today, weeks[-1], end, packages)
    OUT.mkdir(exist_ok=True)
    (OUT / "log.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    (OUT / "week.svg").write_text(svg, encoding="utf-8", newline="\n")
    (OUT / "README.md").write_text(md, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
