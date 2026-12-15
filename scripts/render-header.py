#!/usr/bin/env python3
"""Render the profile artwork with Chrome and the fonts and mascot from nheer.io.

Run after installing the website dependencies. Override NHEER_SITE or CHROME
if the website checkout or browser is in a different location.
"""
import base64
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(os.getenv("NHEER_SITE", ROOT.parent / "nheer.io"))
FONTS = SITE / "node_modules/@fontsource-variable"
CHROME = os.getenv("CHROME") or shutil.which("google-chrome") or shutil.which("chromium") or (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
)


def data(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def style(theme):
    sans = FONTS / "bricolage-grotesque/files/bricolage-grotesque-latin-standard-normal.woff2"
    mono = FONTS / "jetbrains-mono/files/jetbrains-mono-latin-wght-normal.woff2"
    colors = {
        "light": ("#f8f6ff", "#211830", "#6942c2", "#50445f", "#eadffd", "#ae6918"),
        "dark": ("#171320", "#f7f4ff", "#b89cff", "#d0c8e1", "#33254d", "#ffc270"),
    }
    base, ink, accent, muted, fill, gold = colors[theme]
    return f"""
    @font-face {{font-family: Bricolage; src: url({data(sans, 'font/woff2')}); font-weight: 100 900}}
    @font-face {{font-family: JetBrains; src: url({data(mono, 'font/woff2')}); font-weight: 100 800}}
    body {{margin:0; overflow:hidden; background:{base}; color:{ink}; font: 500 24px Bricolage;
           --accent:{accent}; --muted:{muted}; --fill:{fill}; --gold:{gold}}}
    svg, img {{position:absolute}}
    small {{font: 600 16px JetBrains; color:var(--accent)}}
    """


def header():
    inky = data(SITE / "public/assets/articles/2026/inky-poster.svg", "image/svg+xml")
    waves = "".join(
        f'<path transform="translate(0 {i * 10})" d="M385 184 C570 188 510 24 695 50 S875 25 955 -50"/>'
        for i in range(-14, 23)
    )
    return f"""
    <style>
    main {{padding:32px 48px; position:relative}}
    h1 {{font:800 71px/1 Bricolage; letter-spacing:-3.5px; margin:9px 0}}
    span {{color:var(--accent)}}
    p {{color:var(--muted); margin:0; font-size:24px; letter-spacing:-.4px}}
    img {{width:294px; right:22px; top:-41px; transform:rotate(8deg)}}
    svg {{mask-image:linear-gradient(90deg, transparent 40%, black 82%)}}
    </style>
    <svg width="900" height="210" fill="none" stroke="var(--accent)" opacity=".34">{waves}</svg>
    <main>
      <small>❯ nheer.com &nbsp; / &nbsp; Ansbach, Germany</small>
      <h1>Niklas Heer<span>.</span></h1>
      <p>Platform engineering &amp; developer tools</p>
    </main>
    <img src="{inky}" alt="Inky">
    """


def diagram():
    rows = [("Zeile", "Which files should I see?"),
            ("Yearwood", "Who gets a ticket?"),
            ("Lithra", "What goes into a Linux build?")]
    labels = "".join(f"<section><b>{name}</b>{question}</section>" for name, question in rows)
    return f"""
    <style>
    main {{position:absolute; left:32px; top:62px; width:214px; height:108px; border-radius:17px;
           background:var(--fill); display:grid; text-align:center; align-content:center; gap:3px}}
    strong {{font-size:36px; letter-spacing:-1px}}
    small {{font-size:17px}}
    aside {{position:absolute; left:355px; top:20px; color:var(--muted); font-size:24px}}
    section {{display:flex; align-items:center; height:64px; letter-spacing:-.45px}}
    b {{width:153px; font-size:27px; color:var(--accent)}}
    </style>
    <svg width="900" height="232" fill="none" stroke="var(--accent)" stroke-width="2.5">
      <path d="M240 116H338 M269 116C308 116 278 52 317 52H338 M269 116C308 116 278 180 317 180H338"/>
      <g fill="var(--gold)" stroke="none">
        <circle cx="335" cy="52" r="5"/><circle cx="335" cy="116" r="5"/><circle cx="335" cy="180" r="5"/>
      </g>
    </svg>
    <main><strong>Morrow</strong><small>embedded in</small></main>
    <aside>{labels}</aside>
    """


def render(folder, theme, name, height, content):
    page = folder / f"{name}-{theme}.html"
    page.write_text(f'<!doctype html><meta charset="utf-8"><style>{style(theme)}</style>{content}')
    output = ROOT / "assets" / f"{page.stem}.png"
    subprocess.run([
        CHROME, "--headless", "--hide-scrollbars", "--disable-background-networking",
        f"--user-data-dir={folder / 'chrome'}", "--force-device-scale-factor=2",
        f"--window-size=900,{height}", "--virtual-time-budget=1200",
        f"--screenshot={output}", page.as_uri()
    ], check=True)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for theme in ("light", "dark"):
            render(Path(folder), theme, "header", 210, header())
            render(Path(folder), theme, "morrow-map", 232, diagram())
