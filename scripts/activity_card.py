"""Render a 12-week GitHub chart from public repository contributions only."""

from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

KINDS = {"commits": "commit", "prs": "pullRequest",
         "reviews": "pullRequestReview", "issues": "issue"}
THEMES = {
    "light": ("#f8f6ff", "#211830", "#584b6b", "#7141cc", "#d5c6f4", "#ae6918"),
    "dark": ("#171320", "#f7f4ff", "#d0c8e1", "#b89cff", "#44345e", "#ffc270"),
}


def query(start, end):
    fields = []
    for key, prefix in KINDS.items():
        fields.append(f"""
          {key}: {prefix}ContributionsByRepository(maxRepositories:100) {{
            repository {{ id visibility owner {{ login }} }}
            contributions(first:100) {{
              nodes {{ occurredAt {'commitCount' if key == 'commits' else ''} }}
              pageInfo {{ hasNextPage }}
            }}
          }}
        """)
    return f"""
      query {{
        user(login:"niklas-heer") {{
          login followers {{ totalCount }}
          contributionsCollection(from:"{start}T00:00:00Z",to:"{end}T23:59:59Z") {{
            {''.join(fields)}
          }}
        }}
      }}
    """


def count(value):
    if type(value) is not int or value < 0:
        raise ValueError("Invalid count")
    return value


def summarize(user, start):
    if user["login"].lower() != "niklas-heer":
        raise ValueError("Unexpected account")
    weeks = [0] * 12
    projects, outside = set(), set()
    totals = {}
    for kind in KINDS:
        totals[kind] = 0
        groups = user["contributionsCollection"][kind]
        if len(groups) >= 100:
            raise ValueError("Repository sample may be incomplete")
        for group in groups:
            repo = group["repository"]
            if not repo or repo.get("visibility") != "PUBLIC":
                continue
            events = group["contributions"]
            if events["pageInfo"]["hasNextPage"] is not False:
                raise ValueError("Incomplete contribution history")
            for event in events["nodes"]:
                day = datetime.fromisoformat(event["occurredAt"]).astimezone(timezone.utc).date()
                week = (day - start).days // 7
                if not 0 <= week < 12:
                    continue
                amount = count(event["commitCount"]) if kind == "commits" else 1
                weeks[week] += amount
                totals[kind] += amount
                projects.add(repo["id"])
                if repo["owner"]["login"].lower() != "niklas-heer":
                    outside.add(repo["id"])
    return dict(totals, weeks=weeks, projects=len(projects), outside=len(outside),
                followers=count(user["followers"]["totalCount"]))


def caption(s, start, end):
    return (f"Public GitHub activity from {start} through {end}. "
            f"{s['commits']:,} commits, {s['prs']:,} pull requests, "
            f"{s['reviews']:,} reviews and {s['issues']:,} issues across "
            f"{s['projects']} repositories, {s['outside']} outside my account. "
            f"{s['followers']:,} followers.")


def chart(s, start, end, theme):
    bg, ink, muted, accent, rule, gold = THEMES[theme]
    weeks = s["weeks"]
    peak = max(weeks)
    marks = []
    for i, n in enumerate(weeks):
        x = 432 + i * 40
        h = round(113 * n / max(peak, 1))
        color = gold if n == peak and n else accent
        if n:
            marks.append(f'<rect x="{x}" y="{202-h}" width="27" height="{h}" rx="5" fill="{color}"/>')
        marks.append(f'<text x="{x+13.5}" y="{193-h}" text-anchor="middle" fill="{ink}">{n}</text>')
    metrics = [("Commits", s["commits"]), ("Pull requests", s["prs"]),
               ("Reviews", s["reviews"]), ("Issues opened", s["issues"])]
    for i, (label, n) in enumerate(metrics):
        x, y = 33 + 177 * (i % 2), 97 + 80 * (i // 2)
        marks.append(f'<text class="value" x="{x}" y="{y}">{n:,}</text>'
                     f'<text class="label" x="{x}" y="{y+22}">{label}</text>')
    return f"""<!doctype html><meta charset="utf-8">
    <style>
    body {{ margin:0; background:{bg} }}
    svg {{ font: bold 14px monospace; fill:{muted} }}
    .title {{ fill:{accent}; letter-spacing:1.6px }}
    .label {{ font: 16px Arial, sans-serif }}
    .value {{ font:bold 40px Arial,sans-serif; letter-spacing:-1.6px; fill:{ink} }}
    .foot {{ font: bold 17px Arial,sans-serif; fill:{ink} }}
    </style>
    <svg width="928" height="302" xmlns="http://www.w3.org/2000/svg">
      <path d="M398 30V225 M32 250H896 M428 203H898" stroke="{rule}" fill="none"/>
      <text x="33" y="41" class="title">PUBLIC ACTIVITY</text>
      <text x="430" y="41" class="title">CONTRIBUTIONS BY WEEK</text>
      <text x="897" y="41" text-anchor="end">{sum(weeks):,} total</text>
      {''.join(marks)}
      <text x="431" y="226">{start:%d %b %Y}</text>
      <text x="897" y="226" text-anchor="end">{end:%d %b %Y}</text>
      <text x="33" y="282" class="foot">{s['projects']} repositories · {s['outside']} outside my account</text>
      <text x="896" y="282" class="foot" text-anchor="end">{s['followers']:,} followers</text>
    </svg>"""


def render_cards(github, assets, today):
    start, end = today - timedelta(days=84), today - timedelta(days=1)
    stats = summarize(github(query(start, end))["user"], start)
    chrome = shutil.which("google-chrome") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with TemporaryDirectory() as tmp:
        page = Path(tmp) / "card.html"
        for theme in THEMES:
            page.write_text(chart(stats, start, end, theme))
            output = Path(tmp) / f"activity-{theme}.png"
            subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars",
                            "--disable-background-networking", "--no-first-run",
                            "--force-device-scale-factor=2", "--window-size=928,302",
                            f"--user-data-dir={tmp}/chrome", f"--screenshot={output}",
                            page.as_uri()], check=True, capture_output=True, timeout=30)
            if not output.is_file():
                raise ValueError("Missing chart")
        for image in Path(tmp).glob("activity-*.png"):
            shutil.copyfile(image, assets / image.name)
    return caption(stats, start, end)
