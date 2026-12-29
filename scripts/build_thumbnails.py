#!/usr/bin/env python3
"""
Multi-Series 1280x720 InWithYou Thumbnail Generator
===================================================
Generates crisp lossless PNG thumbnails matching InWithYou Editorial Paper (light)
for individual episodes and Forest Cinema (dark) for series covers & compilations,
preserving the bottom-right 220x80px YouTube timestamp safe zone.

Usage:
    python3 scripts/build_thumbnails.py --series s02_ai_assisted_building
"""

import argparse
import html
import json
import os
import shutil
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SERIES_DIR = ROOT / "series"
BUILD_DIR = ROOT / "build"

ACCENTS = {
    "clay":  ("#a5572f", "#f5eae3"),
    "teal":  ("#1f5c54", "#e7f0ec"),
    "slate": ("#2f5568", "#e7eff3"),
    "moss":  ("#2f6647", "#e6f1ea"),
    "brick": ("#9c3d35", "#f7e9e7"),
    "ochre": ("#9f6f20", "#f7efe0"),
    "plum":  ("#634666", "#f1ebf2"),
}


def find_browser() -> str | None:
    for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(c):
            return c
    return shutil.which("google-chrome") or shutil.which("chromium")


def render_thumb_html(dark: bool, badge: str, phase: str, headline: str, accent_key: str, g_kicker: str, g_big: str, g_sub: str) -> str:
    accent, accent_soft = ACCENTS.get(accent_key, ACCENTS["teal"])
    if dark:
        paper, surface, ink, muted, line = "#111815", "#17211d", "#f3eee5", "#c4bdb2", "#3b443f"
        accent_draw = "#e09a70" if accent_key == "clay" else "#75c2b6"
        soft_draw = "#23322c"
    else:
        paper, surface, ink, muted, line = "#faf7f1", "#fffdf8", "#1f2a24", "#665e55", "#d9cfbf"
        accent_draw, soft_draw = accent, accent_soft

    big_size = "116px" if len(g_big) <= 3 else ("92px" if len(g_big) <= 5 else "72px")
    hl_size = "96px" if len(headline) <= 18 else "82px"

    return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=IBM+Plex+Mono:wght@600;700&family=Inter:wght@600;700;800&display=swap" rel="stylesheet" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1280px; height: 720px; overflow: hidden; background: {paper}; color: {ink}; font-family: 'Inter', system-ui, sans-serif; }}
  .frame {{ position: relative; width: 1280px; height: 720px; padding: 60px 64px 64px; display: flex; flex-direction: column; justify-content: space-between; }}
  .frame::before {{ content: ""; position: absolute; inset: 0; background-image: linear-gradient(to right, {line}44 1px, transparent 1px), linear-gradient(to bottom, {line}44 1px, transparent 1px); background-size: 64px 64px; opacity: 0.45; }}
  .top-rule {{ position: absolute; top: 0; left: 0; right: 0; height: 8px; background: #a5572f; z-index: 3; }}
  .top-row {{ position: relative; z-index: 2; display: flex; align-items: center; gap: 18px; }}
  .badge {{ background: #a5572f; color: #faf7f1; font-size: 26px; font-weight: 800; letter-spacing: 0.07em; text-transform: uppercase; padding: 10px 22px; border-radius: 999px; }}
  .phase {{ font-family: 'IBM Plex Mono', monospace; font-size: 24px; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase; color: {muted}; }}
  .main {{ position: relative; z-index: 2; display: grid; grid-template-columns: 1.25fr 0.95fr; gap: 44px; align-items: center; flex: 1; padding-bottom: 24px; }}
  .headline {{ font-family: 'Fraunces', Georgia, serif; font-size: {hl_size}; font-weight: 700; line-height: 1.02; letter-spacing: -0.03em; color: {ink}; }}
  .card {{ background: {surface}; border: 3px solid {accent_draw}; border-radius: 28px 28px 8px 28px; padding: 40px 36px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; min-height: 330px; box-shadow: 0 18px 44px rgba(0,0,0,0.08); }}
  .g-kicker {{ font-family: 'IBM Plex Mono', monospace; font-size: 22px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: {accent_draw}; background: {soft_draw}; padding: 8px 18px; border-radius: 999px; }}
  .g-big {{ font-family: 'Fraunces', Georgia, serif; font-size: {big_size}; font-weight: 700; line-height: 1.0; color: {accent_draw}; text-align: center; }}
  .g-sub {{ font-family: 'IBM Plex Mono', monospace; font-size: 24px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: {muted}; text-align: center; }}
  .footer-mark {{ position: relative; z-index: 2; font-family: 'Fraunces', Georgia, serif; font-size: 26px; font-weight: 600; color: {muted}; }}
</style></head>
<body><div class="frame">
  <div class="top-rule"></div>
  <div class="top-row"><span class="badge">{html.escape(badge)}</span><span class="phase">{html.escape(phase)}</span></div>
  <div class="main">
    <div class="headline">{html.escape(headline)}</div>
    <div class="card">
      <div class="g-kicker">{html.escape(g_kicker)}</div>
      <div class="g-big">{html.escape(g_big)}</div>
      <div class="g-sub">{html.escape(g_sub)}</div>
    </div>
  </div>
  <div class="footer-mark">inwithyou.com · Free Builder Series</div>
</div></body></html>"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--series", required=True)
    args = parser.parse_args()

    scripts_dir = SERIES_DIR / args.series / "scripts"
    out_dir = BUILD_DIR / args.series / "thumbnails"
    out_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(scripts_dir.glob("ep*.json"))
    if not files:
        print(f"No scripts found in {scripts_dir}", file=sys.stderr)
        sys.exit(1)

    exe = find_browser()
    launch_kwargs = {"args": ["--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage", "--disable-gpu"]}
    if exe:
        launch_kwargs["executable_path"] = exe

    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        for f in files:
            d = json.loads(f.read_text(encoding="utf-8"))
            th = d["thumbnail"]
            ep = str(d["ep_num"]).zfill(2)
            out_png = out_dir / f"ep{ep}_{d['slug']}.png"
            doc = render_thumb_html(
                dark=bool(th.get("dark", False)),
                badge=th["badge"],
                phase=th["phase_tag"],
                headline=th["headline"],
                accent_key=d.get("accent", "teal"),
                g_kicker=th["graphic_kicker"],
                g_big=th["graphic_big"],
                g_sub=th["graphic_sub"],
            )
            page.set_content(doc, wait_until="load")
            page.evaluate("() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 3000))])")
            page.wait_for_timeout(120)
            page.screenshot(path=str(out_png), type="png")
            print(f"[THUMB] {out_png.name} ({out_png.stat().st_size // 1024} KB)")
        browser.close()


if __name__ == "__main__":
    main()
