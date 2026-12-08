#!/usr/bin/env python3
"""Regenerates assets/telemetry-strip.svg from live GitHub GraphQL telemetry."""

from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import urllib.request
from xml.sax.saxutils import escape

USERNAME = os.environ.get("GITHUB_USERNAME", "Abdulbosit1215")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_PATH = pathlib.Path(__file__).resolve().parent.parent / "assets" / "telemetry-strip.svg"

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      contributionCalendar { totalContributions }
    }
  }
}
"""

FALLBACK_DATA = {
    "repos": 35,
    "contributions": 156,
    "followers": 14,
    "languages": [
        ("TypeScript", 61.2, "#9cc3ff"),
        ("Python", 21.0, "#3fb96b"),
        ("JavaScript", 8.0, "#e5a00d"),
        ("CSS & HTML", 9.8, "#6f8096"),
    ],
}

COLOR_MAP = {
    "TypeScript": "#9cc3ff",
    "Python": "#3fb96b",
    "JavaScript": "#e5a00d",
    "CSS": "#7c8ea6",
    "HTML": "#c084fc",
    "Shell": "#5eead4",
    "Astro": "#fb923c",
    "Dockerfile": "#64748b",
}


def fetch_stats() -> dict:
    if not TOKEN:
        return FALLBACK_DATA

    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-telemetry",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    user = data["data"]["user"]
    lang_bytes: dict[str, int] = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in ("CSS", "HTML"):
                name = "CSS & HTML"
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    total_bytes = sum(lang_bytes.values()) or 1
    ordered = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top = ordered[:3]
    other_bytes = sum(v for _, v in ordered[3:])
    if other_bytes > 0:
        top.append(("Other", other_bytes))

    languages = []
    for name, size in top:
        pct = round((size / total_bytes) * 100.0, 1)
        color = COLOR_MAP.get(name, "#6f8096")
        languages.append((name, pct, color))

    return {
        "repos": int(user["repositories"]["totalCount"]),
        "contributions": int(user["contributionsCollection"]["contributionCalendar"]["totalContributions"]),
        "followers": int(user["followers"]["totalCount"]),
        "languages": languages,
    }


def render_svg(stats: dict) -> str:
    synced = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")
    bar_x = 392
    bar_y = 32
    bar_w = 460
    bar_h = 8

    segments = []
    legend = []
    cursor_x = float(bar_x)
    legend_x = bar_x
    total_pct = sum(pct for _, pct, _ in stats["languages"]) or 100.0

    for idx, (name, pct, color) in enumerate(stats["languages"]):
        seg_w = max(4.0, (pct / total_pct) * bar_w)
        if idx == len(stats["languages"]) - 1:
            seg_w = max(4.0, (bar_x + bar_w) - cursor_x)
        segments.append(
            f'    <rect x="{cursor_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{color}"/>'
        )
        cursor_x += seg_w

        legend.append(
            f'    <circle cx="{legend_x + 4}" cy="60" r="3" fill="{color}"/>'
            f'<text x="{legend_x + 12}" y="64" class="mono" font-size="10.5" fill="#9fb0c4">'
            f'{escape(name)} {pct:.0f}%</text>'
        )
        legend_x += max(96, len(name) * 7 + 44)

    segments_xml = "\n".join(segments)
    legend_xml = "\n".join(legend)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 96" width="880" height="96" role="img" aria-label="Live GitHub telemetry for {escape(USERNAME)}">
  <defs>
    <clipPath id="stripClip">
      <rect x="0" y="0" width="880" height="96" rx="12"/>
    </clipPath>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4"/>
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Inter", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, "SFMono-Regular", "IBM Plex Mono", Menlo, Consolas, monospace; }}
  </style>

  <g clip-path="url(#stripClip)">
    <rect width="880" height="96" fill="#090d13"/>

    <!-- Left metrics -->
    <g transform="translate(26, 30)">
      <text x="0" y="0" class="mono" font-size="10" fill="#6f8096">ORIGINAL REPOS</text>
      <text x="0" y="29" class="sans" font-size="24" font-weight="700" fill="#eef2f7">{stats["repos"]}</text>
      <text x="0" y="46" class="mono" font-size="9.5" fill="#5e6f84">non-fork builds</text>
    </g>

    <line x1="146" y1="22" x2="146" y2="74" stroke="#1e2836" stroke-width="1"/>

    <g transform="translate(168, 30)">
      <text x="0" y="0" class="mono" font-size="10" fill="#6f8096">12-MO ACTIVITY</text>
      <text x="0" y="29" class="sans" font-size="24" font-weight="700" fill="#eef2f7">{stats["contributions"]}</text>
      <text x="0" y="46" class="mono" font-size="9.5" fill="#5e6f84">contributions</text>
    </g>

    <line x1="292" y1="22" x2="292" y2="74" stroke="#1e2836" stroke-width="1"/>

    <g transform="translate(312, 30)">
      <text x="0" y="0" class="mono" font-size="10" fill="#6f8096">SINCE</text>
      <text x="0" y="29" class="sans" font-size="24" font-weight="700" fill="#eef2f7">2022</text>
      <text x="0" y="46" class="mono" font-size="9.5" fill="#5e6f84">{stats["followers"]} followers</text>
    </g>

    <!-- Right language mix bar -->
    <text x="{bar_x}" y="22" class="mono" font-size="10" fill="#6f8096">CODEBASE MIX</text>
    <text x="852" y="22" text-anchor="end" class="mono" font-size="9.5" fill="#5e6f84">SYNCED {escape(synced)}</text>

    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" fill="#171f2b"/>
    <g clip-path="url(#barClip)">
{segments_xml}
    </g>

{legend_xml}

    <rect x="0.5" y="0.5" width="879" height="95" rx="12" fill="none" stroke="#202a38" stroke-width="1"/>
  </g>
</svg>
"""


def main() -> None:
    stats = fetch_stats()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(render_svg(stats), encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({stats['repos']} repos, {stats['contributions']} contributions)")


if __name__ == "__main__":
    main()
