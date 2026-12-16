# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML==6.0.3"]
# ///
"""Run with 'uv run scripts/refresh.py' and an authenticated GitHub CLI."""

from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote
import xml.etree.ElementTree as ET

import yaml

from activity_card import render_cards


README = Path(__file__).resolve().parents[1] / "README.md"
START, END = "<!-- activity:start -->", "<!-- activity:end -->"
SITE = "https://nheer.com"
CATALOG = """
query {
  repository(owner:"niklas-heer", name:"nheer.io") {
    object(expression:"main:src/content/projects") {
      ... on Tree { entries { name object { ... on Blob { text } } } }
    }
  }
}
"""


def github(query):
    response = subprocess.run(
        ["gh", "api", "graphql", "--input", "-"],
        input=json.dumps({"query": query}), text=True, capture_output=True,
        check=True, timeout=60,
    )
    result = json.loads(response.stdout)
    if result.get("errors"):
        raise ValueError("Incomplete GitHub data")
    return result["data"]


def catalog(entries):
    projects = {}
    for entry in entries:
        slug = Path(entry["name"])
        if slug.suffix not in (".md", ".mdx"):
            continue
        _, metadata, _ = entry["object"]["text"].split("---\n", 2)
        project = yaml.safe_load(metadata)
        if project["visibility"] != "public":
            continue
        repo = project["repo"]
        if not re.fullmatch(r"(niklas-heer|morrow-lang)/[a-zA-Z0-9_.-]+", repo):
            raise ValueError("Unexpected project repository")
        projects[repo] = project
    return projects


def activity(projects):
    fields = []
    for i, repo in enumerate(projects):
        owner, name = repo.split("/")
        fields.append(f'''
          p{i}: repository(owner:"{owner}", name:"{name}") {{
            isPrivate isArchived
            defaultBranchRef {{ target {{ ... on Commit {{ committedDate }} }} }}
            latestRelease {{ tagName publishedAt }}
          }}
        ''')
    results = github("query {" + "\n".join(fields) + "}")
    return {repo: results[f"p{i}"] for i, repo in enumerate(projects)}


def label(text):
    # Feed titles and tags belong inside one link, never raw Markdown or HTML.
    text = " ".join(text.split())
    if not text:
        raise ValueError("Empty link text")
    return re.sub(r"([\\`*_[\]|~])", r"\\\1", html.escape(text, quote=False))


def posts(feed):
    links = []
    for item in ET.fromstring(feed).findall("./channel/item")[:2]:
        url = item.findtext("link")
        if not re.fullmatch(r"https://nheer\.com/posts/[\w./-]+/", url):
            raise ValueError("Unexpected article URL")
        links.append(f"[{label(item.findtext('title'))}]({url})")
    return links


def latest(records, limit):
    return " · ".join(link for _, link in sorted(records, reverse=True)[:limit])


def render(projects, stats, feed, selected):
    commits, releases, videos = [], [], []
    for repo, project in projects.items():
        data = stats[repo]
        if data["isPrivate"] or data["isArchived"]:
            continue
        title = label(project["title"])
        url = f"https://github.com/{repo}"
        date = data["defaultBranchRef"]["target"]["committedDate"]
        commits.append((date, f"[{title}]({url})"))
        if release := data["latestRelease"]:
            tag = release["tagName"]
            link = f"{url}/releases/tag/{quote(tag, safe='')}"
            releases.append((release["publishedAt"], f"[{title} {label(tag)}]({link})"))
        video = project.get("video") or {}
        if "youtube" in video:
            video_id = video["youtube"]
            if not re.fullmatch(r"[a-zA-Z0-9_-]{11}", video_id):
                raise ValueError("Unexpected film ID")
            videos.append((str(video["published"]), f"[{title}](https://youtu.be/{video_id})"))

    articles = posts(feed)
    if not all((commits, releases, videos, articles)):
        raise ValueError("Missing activity. Keeping the last successful update.")
    new_posts = [post for post in articles if post not in selected]
    rows = [
        f"| On GitHub | [{len(commits)} public projects]({SITE}/projects/) |",
        "| :--- | :--- |",
        f"| Recent commits | {latest(commits, 3)} |",
        f"| Releases | {latest(releases, 2)} |",
        f"| Videos | {latest(videos, 2)} |",
    ]
    if new_posts:
        rows.append(f"| Posts | {' · '.join(new_posts)} |")
    return "\n".join(rows)


def replace(text, block):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("Expected one activity block")
    before, after = text.split(START)
    _, after = after.split(END)
    return f"{before}{START}\n{block}\n{END}{after}"


def main():
    current = README.read_text()
    entries = github(CATALOG)["repository"]["object"]["entries"]
    projects = catalog(entries)
    feed = subprocess.check_output(
        ["curl", "-fsS", "--max-time", "20", "--retry", "2", f"{SITE}/rss.xml"]
    )
    updated = replace(current, render(projects, activity(projects), feed, current.split(START)[0]))
    alt = render_cards(github, README.parent / "assets", datetime.now(timezone.utc).date())
    picture = (
        '<picture>\n'
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.png">\n'
        f'  <img src="assets/activity-light.png" width="100%" alt="{alt}">\n'
        '</picture>\n\n'
    )
    updated = updated.replace(START + "\n", START + "\n" + picture)
    if updated != current:
        README.write_text(updated)
        print("Updated profile activity")
    else:
        print("Profile activity is current")


if __name__ == "__main__":
    main()
