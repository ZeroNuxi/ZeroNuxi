#!/usr/bin/env python3
"""Generate dark and light animated GitHub telemetry SVGs for ZeroNuxi."""

from __future__ import annotations

import datetime as dt
import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "dark": {
        "filename": "stats-dashboard.svg",
        "bg": "#0D1117",
        "border": "#21262D",
        "card_bg": "#141A24",
        "card_border": "#1E293B",
        "track": "#161B22",
        "divider": "#21262D",
        "title_left": "#58A6FF",
        "title_right": "#10B981",
        "text": "#E6EDF3",
        "muted": "#8B949E",
        "accent_csharp": "#4FC3F7",
        "bar_csharp": "#2B88D8",
        "accent_ts": "#38BDF8",
        "bar_ts": "#0EA5E9",
        "accent_ai": "#C084FC",
        "bar_ai": "#8B5CF6",
        "metric_green": "#22C55E",
        "metric_amber": "#F59E0B",
        "metric_purple": "#A855F7",
        "shimmer": "#FFFFFF",
    },
    "light": {
        "filename": "stats-dashboard-light.svg",
        "bg": "#F8FAFC",
        "border": "#CBD5E1",
        "card_bg": "#FFFFFF",
        "card_border": "#E2E8F0",
        "track": "#E2E8F0",
        "divider": "#CBD5E1",
        "title_left": "#0284C7",
        "title_right": "#059669",
        "text": "#0F172A",
        "muted": "#475569",
        "accent_csharp": "#0284C7",
        "bar_csharp": "#0284C7",
        "accent_ts": "#0369A1",
        "bar_ts": "#0EA5E9",
        "accent_ai": "#7C3AED",
        "bar_ai": "#8B5CF6",
        "metric_green": "#16A34A",
        "metric_amber": "#D97706",
        "metric_purple": "#7C3AED",
        "shimmer": "#FFFFFF",
    },
}


def gh_get(path: str) -> object:
    url = f"https://api.github.com/{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ZeroNuxi-Profile-Metrics",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_metrics() -> dict[str, object]:
    user_repos = gh_get("users/ZeroNuxi/repos?per_page=100")
    org_repos = gh_get("orgs/ZerroDevs/repos?type=public&per_page=100")

    all_public = list(user_repos) + list(org_repos)
    public_count = len(all_public)
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in all_public)

    release_repos = [
        "ZerroDevs/CryoTray",
        "ZerroDevs/CryoUtils",
        "ZerroDevs/CryoTweaks",
        "ZerroDevs/CryoFile",
        "ZeroNuxi/Llama.cpp-runner",
        "ZeroNuxi/NetPulse",
    ]
    total_downloads = 0
    cryotray_tag = "v0.0.113"
    for full_name in release_repos:
        try:
            releases = gh_get(f"repos/{full_name}/releases?per_page=30")
            for idx, rel in enumerate(releases):
                if idx == 0 and full_name == "ZerroDevs/CryoTray" and rel.get("tag_name"):
                    cryotray_tag = str(rel["tag_name"])
                for asset in rel.get("assets", []):
                    total_downloads += int(asset.get("download_count", 0))
        except Exception:
            continue

    return {
        "public_repos": public_count,
        "total_stars": total_stars,
        "total_downloads": total_downloads,
        "cryotray_tag": cryotray_tag,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
    }


def render_svg(theme_name: str, t: dict[str, str], m: dict[str, object]) -> str:
    sfx = theme_name[0].upper()
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 218" width="880" height="218" role="img" aria-label="ZeroNuxi Engineering Proficiency &amp; Live GitHub Telemetry ({theme_name})">
  <defs>
    <linearGradient id="shimmer{sfx}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['shimmer']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['shimmer']}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{t['shimmer']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clipBar1{sfx}"><rect x="24" y="65" width="368" height="8" rx="4"/></clipPath>
    <clipPath id="clipBar2{sfx}"><rect x="24" y="106" width="340" height="8" rx="4"/></clipPath>
    <clipPath id="clipBar3{sfx}"><rect x="24" y="147" width="332" height="8" rx="4"/></clipPath>
  </defs>

  <rect x="1" y="1" width="878" height="216" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Left Column: Stack Mastery -->
  <text x="24" y="30" fill="{t['title_left']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="13.5" font-weight="700">
    Engineering Focus &amp; Stack Proficiency
  </text>

  <!-- Bar 1 -->
  <text x="24" y="57" fill="{t['text']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="11.5" font-weight="600">C# / .NET 10 WPF &amp; Win32 Systems</text>
  <text x="415" y="57" fill="{t['accent_csharp']}" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="700" text-anchor="end">Primary</text>
  <rect x="24" y="65" width="391" height="8" rx="4" fill="{t['track']}"/>
  <rect x="24" y="65" width="368" height="8" rx="4" fill="{t['bar_csharp']}"/>
  <g clip-path="url(#clipBar1{sfx})">
    <rect x="-70" y="65" width="70" height="8" fill="url(#shimmer{sfx})">
      <animate attributeName="x" from="-70" to="420" dur="3.1s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Bar 2 -->
  <text x="24" y="98" fill="{t['text']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="11.5" font-weight="600">TypeScript / Next.js / React 19 / Bun</text>
  <text x="415" y="98" fill="{t['accent_ts']}" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="700" text-anchor="end">Full-Stack</text>
  <rect x="24" y="106" width="391" height="8" rx="4" fill="{t['track']}"/>
  <rect x="24" y="106" width="340" height="8" rx="4" fill="{t['bar_ts']}"/>
  <g clip-path="url(#clipBar2{sfx})">
    <rect x="-70" y="106" width="70" height="8" fill="url(#shimmer{sfx})">
      <animate attributeName="x" from="-70" to="420" dur="3.6s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Bar 3 -->
  <text x="24" y="139" fill="{t['text']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="11.5" font-weight="600">AI Orchestration (MCP, ConPTY, llama.cpp)</text>
  <text x="415" y="139" fill="{t['accent_ai']}" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="700" text-anchor="end">Daily Flow</text>
  <rect x="24" y="147" width="391" height="8" rx="4" fill="{t['track']}"/>
  <rect x="24" y="147" width="332" height="8" rx="4" fill="{t['bar_ai']}"/>
  <g clip-path="url(#clipBar3{sfx})">
    <rect x="-70" y="147" width="70" height="8" fill="url(#shimmer{sfx})">
      <animate attributeName="x" from="-70" to="420" dur="4.1s" repeatCount="indefinite"/>
    </rect>
  </g>

  <text x="24" y="182" fill="{t['muted']}" font-family="ui-monospace, Consolas, monospace" font-size="10.5">
    + Go &#183; Rust &#183; Python &#183; PowerShell &#183; Postgres RLS &#183; Inno Setup CI
  </text>
  <text x="24" y="201" fill="{t['muted']}" font-family="ui-monospace, Consolas, monospace" font-size="9.5">
    LIVE SYNC &#183; {m['updated_utc']} UTC &#183; CRYOTRAY {m['cryotray_tag']}
  </text>

  <line x1="448" y1="22" x2="448" y2="196" stroke="{t['divider']}" stroke-width="1"/>

  <!-- Right Column: Live Telemetry + Standards -->
  <text x="472" y="30" fill="{t['title_right']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="13.5" font-weight="700">
    Live GitHub Telemetry &amp; Engineering Standards
  </text>

  <!-- Live Counters Row -->
  <g transform="translate(472, 44)">
    <rect width="122" height="48" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="18" fill="{t['muted']}" font-family="ui-monospace, Consolas, monospace" font-size="9.5" font-weight="700">PUBLIC REPOS</text>
    <text x="12" y="39" fill="{t['accent_csharp']}" font-family="ui-monospace, Consolas, monospace" font-size="16" font-weight="700">{m['public_repos']}</text>
  </g>

  <g transform="translate(603, 44)">
    <rect width="122" height="48" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="18" fill="{t['muted']}" font-family="ui-monospace, Consolas, monospace" font-size="9.5" font-weight="700">TOTAL STARS</text>
    <text x="12" y="39" fill="{t['metric_amber']}" font-family="ui-monospace, Consolas, monospace" font-size="16" font-weight="700">{m['total_stars']}</text>
  </g>

  <g transform="translate(734, 44)">
    <rect width="122" height="48" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="18" fill="{t['muted']}" font-family="ui-monospace, Consolas, monospace" font-size="9.5" font-weight="700">RELEASE DLs</text>
    <circle cx="108" cy="14" r="3" fill="{t['metric_green']}">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="12" y="39" fill="{t['metric_green']}" font-family="ui-monospace, Consolas, monospace" font-size="16" font-weight="700">{m['total_downloads']}+</text>
  </g>

  <!-- 2x2 Standards Grid -->
  <g transform="translate(472, 102)">
    <rect width="186" height="46" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="19" fill="{t['accent_csharp']}" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700">~3.4 MB Lite</text>
    <text x="12" y="36" fill="{t['muted']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="10">Zero Electron / Chromium bloat</text>
  </g>

  <g transform="translate(670, 102)">
    <rect width="186" height="46" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="19" fill="{t['metric_green']}" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700">Offline-First</text>
    <text x="12" y="36" fill="{t['muted']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="10">Zero telemetry &#183; SHA-256 verified</text>
  </g>

  <g transform="translate(472, 156)">
    <rect width="186" height="46" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="19" fill="{t['metric_amber']}" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700">EN / AR (RTL)</text>
    <text x="12" y="36" fill="{t['muted']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="10">Mirrored bilingual parity &amp; AA</text>
  </g>

  <g transform="translate(670, 156)">
    <rect width="186" height="46" rx="6" fill="{t['card_bg']}" stroke="{t['card_border']}"/>
    <text x="12" y="19" fill="{t['metric_purple']}" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700">Agent-Driven</text>
    <text x="12" y="36" fill="{t['muted']}" font-family="ui-sans-serif, Segoe UI, sans-serif" font-size="10">ConPTY + MCP + CI test gates</text>
  </g>
</svg>
"""


def main() -> None:
    metrics = collect_metrics()
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme_name, theme in THEMES.items():
        svg = render_svg(theme_name, theme, metrics)
        ET.fromstring(svg)
        out_path = ASSETS / theme["filename"]
        out_path.write_text(svg, encoding="utf-8", newline="\n")
        print(f"Wrote {out_path.name}: {metrics}")


if __name__ == "__main__":
    main()
