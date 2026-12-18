"""Render a profile card from public, merged upstream pull requests."""
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ACCOUNT = "SJ2006-stack"
today = datetime.now(timezone.utc).date()
monday = today - timedelta(days=today.weekday())
weeks = [monday - timedelta(weeks=offset) for offset in reversed(range(8))]
query = f"is:pr is:merged is:public author:{ACCOUNT} -user:{ACCOUNT} merged:>={weeks[0]}"
headers = {"Accept": "application/vnd.github+json"}
if token := os.getenv("GH_TOKEN"):
    headers["Authorization"] = f"Bearer {token}"

pulls = []
for page in range(1, 11):
    params = urlencode({"q": query, "sort": "updated", "order": "desc",
                        "per_page": 100, "page": page})
    request = Request(f"https://api.github.com/search/issues?{params}", headers=headers)
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result["incomplete_results"] or result["total_count"] > 1000:
        raise RuntimeError("GitHub returned incomplete search results")
    pulls.extend(result["items"])
    if len(pulls) >= result["total_count"]:
        break

pulls.sort(key=lambda pr: pr["pull_request"]["merged_at"], reverse=True)
counts = Counter()
for pr in pulls:
    merged = date.fromisoformat(pr["pull_request"]["merged_at"][:10])
    counts[merged - timedelta(days=merged.weekday())] += 1

repositories = {pr["repository_url"] for pr in pulls}
height = 318 + 52 * max(1, min(3, len(pulls)))
parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" viewBox="0 0 840 {height}" role="img" aria-labelledby="title desc">
<title id="title">Open source contributions</title>
<desc id="desc">{len(pulls)} merged upstream pull requests across {len(repositories)} public repositories in eight calendar weeks.</desc>
<defs><linearGradient id="background" x2="1" y2="1" gradientUnits="objectBoundingBox">
<stop stop-color="#131d30"/><stop offset="1" stop-color="#0c1220"/>
</linearGradient></defs>
<rect x="1" y="1" width="838" height="{height - 2}" rx="21" fill="url(#background)" stroke="#30415d"/>
<g font-family="system-ui, sans-serif">
<text x="32" y="53" fill="#f0f5ff" font-size="31" font-weight="700">Open source contributions</text>
<text x="32" y="82" fill="#aebdd5" font-size="15">Public upstream PRs merged · Last 8 calendar weeks</text>
<text x="32" y="154" fill="#75efcc" font-size="52" font-weight="700">{len(pulls)}</text>
<text x="32" y="180" fill="#b8c7df" font-size="15">merged PRs</text>
<text x="32" y="231" fill="#f0f5ff" font-size="28" font-weight="700">{len(repositories)}</text>
<text x="32" y="253" fill="#b8c7df" font-size="15">repositories</text>
<path d="M238 115V255 M274 226H807 M32 275H808" stroke="#30415d"/>
<text x="32" y="307" fill="#f0f5ff" font-size="18" font-weight="650">Latest merges</text>
''']

peak = max(counts.values(), default=1)
for index, week in enumerate(weeks):
    x = 275 + index * 68
    count = counts[week]
    bar_height = max(3, round(88 * count / peak))
    color = "#75efcc" if week == monday else "#5785ee"
    parts.append(f'<rect x="{x}" y="{225 - bar_height}" width="54" height="{bar_height}" rx="4" fill="{color}"/>')
    parts.append(f'<text x="{x + 27}" y="{216 - bar_height}" text-anchor="middle" fill="#edf4ff" font-size="15">{count}</text>')
    parts.append(f'<text x="{x + 27}" y="249" text-anchor="middle" fill="#b8c7df" font-size="13">{week:%b} {week.day}</text>')

for index, pr in enumerate(pulls[:3]):
    y = 335 + index * 52
    repo = pr["repository_url"].split("/repos/", 1)[1]
    title = " ".join(pr["title"].split())
    title = title if len(title) <= 75 else title[:74].rstrip() + "…"
    merged = date.fromisoformat(pr["pull_request"]["merged_at"][:10])
    parts.append(f'<text x="32" y="{y}" fill="#75efcc" font-size="14">{escape(repo)} #{pr["number"]}</text>')
    parts.append(f'<text x="32" y="{y + 21}" fill="#e0eaff" font-size="15">{escape(title)}</text>')
    parts.append(f'<text x="807" y="{y}" text-anchor="end" fill="#b8c7df" font-size="13">{merged:%b} {merged.day}</text>')

if not pulls:
    parts.append('<text x="32" y="346" fill="#b8c7df" font-size="15">No upstream merges in this window.</text>')
parts.append("</g></svg>")
Path("contributions.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
