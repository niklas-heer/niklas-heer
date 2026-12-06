#!/usr/bin/env python3
"""Render dark and light GitHub profile header banners (1800x460, 2x retina)."""

from __future__ import annotations

import base64
import pathlib
import subprocess
import tempfile

CHROME = "/opt/google/chrome/chrome"
ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
MEMOJI = ASSETS / "nheer-memoji.png"


def build_html(theme: str, memoji_b64: str) -> str:
    if theme == "dark":
        page_bg = "#0d1117"
        card_bg = "#131019"
        card_border = "#2d2640"
        grid_rgba = "180, 157, 255, 0.055"
        glow_rgba = "169, 139, 255, 0.20"
        glow2_rgba = "108, 198, 255, 0.08"
        ink = "#f6f3fc"
        sub = "#d4cde6"
        muted = "#9990b0"
        accent = "#b49dff"
        strip = "linear-gradient(90deg, #b49dff 0%, rgba(180,157,255,0.22) 65%, transparent 100%)"
        shadow = "0 18px 42px -22px rgba(0,0,0,0.75)"
    else:
        page_bg = "#ffffff"
        card_bg = "#f8f7fc"
        card_border = "#dfd9ee"
        grid_rgba = "109, 74, 255, 0.065"
        glow_rgba = "124, 92, 255, 0.14"
        glow2_rgba = "56, 189, 248, 0.08"
        ink = "#161221"
        sub = "#362f4a"
        muted = "#635a7a"
        accent = "#6d4aff"
        strip = "linear-gradient(90deg, #6d4aff 0%, rgba(109,74,255,0.22) 65%, transparent 100%)"
        shadow = "0 16px 38px -22px rgba(32,20,66,0.22)"

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    width: 900px;
    height: 224px;
    background: {card_bg};
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }}
  body {{
    font-family: "Inter", "Plus Jakarta Sans", "DejaVu Sans", system-ui, -apple-system, sans-serif;
  }}
  .card {{
    position: relative;
    width: 100%;
    height: 100%;
    background: {card_bg};
    border: 1.5px solid {card_border};
    overflow: hidden;
    display: grid;
    grid-template-columns: minmax(0, 1.02fr) minmax(0, 1.02fr);
    align-items: center;
    gap: 24px;
    padding: 24px 32px;
  }}
  .strip {{
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: {strip};
  }}
  .grid {{
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba({grid_rgba}) 1px, transparent 1px),
      linear-gradient(90deg, rgba({grid_rgba}) 1px, transparent 1px);
    background-size: 28px 28px;
    background-position: center;
    -webkit-mask-image: radial-gradient(ellipse 85% 85% at 52% 50%, #000 30%, transparent 95%);
  }}
  .glow {{
    position: absolute;
    right: -40px;
    top: -110px;
    width: 480px;
    height: 400px;
    background: radial-gradient(ellipse at center, rgba({glow_rgba}), transparent 66%);
  }}
  .glow2 {{
    position: absolute;
    left: -80px;
    bottom: -140px;
    width: 380px;
    height: 300px;
    background: radial-gradient(ellipse at center, rgba({glow2_rgba}), transparent 68%);
  }}
  .left {{
    position: relative;
    z-index: 1;
    display: flex;
    flex-direction: column;
    gap: 11px;
  }}
  .identity {{
    display: flex;
    align-items: center;
    gap: 14px;
  }}
  .memoji {{
    width: 62px;
    height: 62px;
    object-fit: contain;
    flex-shrink: 0;
    filter: drop-shadow(0 6px 12px rgba(0,0,0,0.22));
  }}
  .name-block {{
    display: flex;
    flex-direction: column;
    gap: 2px;
  }}
  h1 {{
    margin: 0;
    font-size: 31px;
    font-weight: 800;
    letter-spacing: -0.035em;
    line-height: 1.05;
    color: {ink};
  }}
  .motto {{
    margin: 0;
    font-size: 14.5px;
    font-weight: 600;
    color: {accent};
    letter-spacing: -0.01em;
  }}
  .role {{
    margin: 0;
    font-size: 13.5px;
    line-height: 1.45;
    color: {sub};
  }}
  .loc {{
    margin: 0;
    font-family: "JetBrainsMono Nerd Font", "JetBrains Mono", ui-monospace, monospace;
    font-size: 11.5px;
    color: {muted};
  }}
  .terminal {{
    position: relative;
    z-index: 1;
    background: #14111c;
    border: 1px solid #2f2940;
    border-radius: 11px;
    color: #ece8f4;
    font-family: "JetBrainsMono Nerd Font", "JetBrains Mono", ui-monospace, monospace;
    font-size: 11.5px;
    line-height: 1.5;
    box-shadow: 0 1px 0 rgba(255,255,255,0.04) inset, 0 18px 34px -18px rgba(0,0,0,0.72);
    overflow: hidden;
  }}
  .bar {{
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    padding: 6px 11px;
    background: #1e1a28;
    border-bottom: 1px solid #2f2940;
  }}
  .dots {{
    display: flex;
    gap: 6px;
  }}
  .dots i {{
    width: 9px;
    height: 9px;
    border-radius: 50%;
    display: block;
    background: #ff5f57;
    opacity: 0.88;
  }}
  .dots i:nth-child(2) {{ background: #febc2e; }}
  .dots i:nth-child(3) {{ background: #28c840; }}
  .bar-title {{
    font-size: 10.5px;
    color: #9a92ad;
  }}
  .screen {{
    padding: 11px 15px 12px;
  }}
  .cmd-line {{
    margin: 0 0 6px;
  }}
  .prompt {{
    color: #b49dff;
    margin-right: 8px;
    font-weight: 700;
  }}
  .cmd {{
    font-weight: 600;
    color: #f4f1fa;
  }}
  .kv {{
    display: grid;
    grid-template-columns: 56px minmax(0, 1fr);
    gap: 3px 10px;
    margin: 0 0 8px;
  }}
  .k {{
    color: #8f86a8;
  }}
  .v {{
    color: #d7d0e8;
    white-space: nowrap;
  }}
  .v b {{
    color: #b49dff;
    font-weight: 600;
  }}
  .cursor-line {{
    margin: 0;
  }}
  .cursor {{
    display: inline-block;
    width: 7px;
    height: 13px;
    background: #b49dff;
    vertical-align: -2px;
  }}
</style>
</head>
<body>
  <div class="card">
    <div class="strip"></div>
    <div class="grid"></div>
    <div class="glow"></div>
    <div class="glow2"></div>
    <div class="left">
      <div class="identity">
        <img class="memoji" src="data:image/png;base64,{memoji_b64}" alt="" />
        <div class="name-block">
          <h1>Niklas Heer</h1>
          <p class="motto">Less friction. More building.</p>
        </div>
      </div>
      <p class="role">Engineering Manager at Tradebyte · Developer tools maker.<br/>Small, focused open-source tools for people and coding agents.</p>
      <p class="loc">Ansbach, Germany · nheer.com</p>
    </div>
    <div class="terminal">
      <div class="bar">
        <span class="dots"><i></i><i></i><i></i></span>
        <span class="bar-title">niklas@nheer: ~</span>
        <span></span>
      </div>
      <div class="screen">
        <p class="cmd-line"><span class="prompt">❯</span><span class="cmd">whoami --shape</span></p>
        <div class="kv">
          <span class="k">design</span><span class="v">local-first · one binary · Git files</span>
          <span class="k">built</span><span class="v">for people and coding agents</span>
          <span class="k">stack</span><span class="v">Rust · Go · TypeScript · Swift · Lua</span>
          <span class="k">more</span><span class="v"><b>nheer.com/projects</b> (films &amp; stats)</span>
        </div>
        <p class="cursor-line"><span class="prompt">❯</span><span class="cursor"></span></p>
      </div>
    </div>
  </div>
</body>
</html>
"""


def render(theme: str, memoji_b64: str) -> None:
    out_png = ASSETS / f"header-{theme}.png"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(build_html(theme, memoji_b64))
        html_path = pathlib.Path(f.name)
    try:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                "--window-size=900,224",
                f"--screenshot={out_png}",
                html_path.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        html_path.unlink(missing_ok=True)
    print(f"Rendered {out_png} ({out_png.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    memoji_b64 = base64.b64encode(MEMOJI.read_bytes()).decode("ascii")
    render("dark", memoji_b64)
    render("light", memoji_b64)


if __name__ == "__main__":
    main()
