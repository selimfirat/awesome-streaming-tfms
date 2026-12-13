#!/usr/bin/env python3
"""
Catalog integrity validator for awesome-streaming-tfms.

Checks:
1. Offline schema and cross-file consistency across papers.json, repos.json,
   papers.bib, and README.md (including header badge counts and prose checks).
2. Optional live link verification (--check-links): verifies arXiv landing
   pages and compares arXiv citation_title metadata against papers.json, and
   verifies GitHub repository availability.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Tuple

USER_AGENT = "Mozilla/5.0 (compatible; awesome-streaming-tfms-ci/1.0)"
BOT_BLOCKED_HOSTS = ("dl.acm.org", "ieeexplore.ieee.org", "link.springer.com", "onlinelibrary.wiley.com")


def normalize_title(text: str) -> str:
    text = html.unescape(text or "")
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return re.sub(r"\s+", " ", text).strip()


def validate_offline(repo_root: Path) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    papers_path = repo_root / "papers.json"
    repos_path = repo_root / "repos.json"
    bib_path = repo_root / "papers.bib"
    readme_path = repo_root / "README.md"

    for p in (papers_path, repos_path, bib_path, readme_path):
        if not p.exists():
            errors.append(f"Missing required file: {p.name}")
    if errors:
        return errors, warnings

    papers: List[Dict[str, Any]] = json.loads(papers_path.read_text(encoding="utf-8"))
    repos: List[Dict[str, Any]] = json.loads(repos_path.read_text(encoding="utf-8"))
    bib_text = bib_path.read_text(encoding="utf-8")
    readme_text = readme_path.read_text(encoding="utf-8")

    # 1. Validate papers.json
    seen_keys = set()
    req_paper_fields = ("key", "title", "authors", "year", "citations", "url", "category", "summary")
    for idx, item in enumerate(papers):
        k = item.get("key")
        if not k:
            errors.append(f"papers.json[{idx}]: missing 'key'")
            continue
        if k in seen_keys:
            errors.append(f"papers.json: duplicate key '{k}'")
        seen_keys.add(k)
        for field in req_paper_fields:
            if field not in item or item[field] is None or item[field] == "":
                errors.append(f"papers.json[{k}]: missing or empty '{field}'")
        if "—" in (item.get("summary") or ""):
            warnings.append(f"papers.json[{k}]: summary contains em-dash")
        if item.get("title") and item["title"] not in readme_text:
            errors.append(f"README.md missing paper title for '{k}': {item['title']}")

    # 2. Validate repos.json
    seen_slugs = set()
    req_repo_fields = ("slug", "url", "stars", "stars_human", "category", "description")
    for idx, item in enumerate(repos):
        slug = item.get("slug")
        if not slug:
            errors.append(f"repos.json[{idx}]: missing 'slug'")
            continue
        if slug.lower() in seen_slugs:
            errors.append(f"repos.json: duplicate slug '{slug}'")
        seen_slugs.add(slug.lower())
        for field in req_repo_fields:
            if field not in item or item[field] is None or item[field] == "":
                errors.append(f"repos.json[{slug}]: missing or empty '{field}'")
        if slug not in readme_text:
            errors.append(f"README.md missing repository slug '{slug}'")

    # 3. Validate BibTeX entry count
    bib_entries = re.findall(r"^@[a-zA-Z]+\{", bib_text, flags=re.MULTILINE)
    if len(bib_entries) != len(papers):
        errors.append(f"papers.bib has {len(bib_entries)} entries, expected {len(papers)} from papers.json")

    # 4. Validate README header badge counts
    m_papers = re.search(r"img\.shields\.io/badge/papers-(\d+)-", readme_text)
    if not m_papers or int(m_papers.group(1)) != len(papers):
        errors.append(f"README.md papers badge mismatch (badge={m_papers.group(1) if m_papers else 'missing'}, papers.json={len(papers)})")

    m_repos = re.search(r"img\.shields\.io/badge/repos-(\d+)-", readme_text)
    if not m_repos or int(m_repos.group(1)) != len(repos):
        errors.append(f"README.md repos badge mismatch (badge={m_repos.group(1) if m_repos else 'missing'}, repos.json={len(repos)})")

    if "—" in readme_text:
        warnings.append("README.md contains an em-dash character")

    return errors, warnings


def http_get(url: str, headers: Dict[str, str], timeout: int = 15) -> Tuple[int, str]:
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(65536).decode("utf-8", errors="replace")
            return resp.status, body
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return 0, ""


def validate_live_links(repo_root: Path, delay: float = 0.25) -> Tuple[List[str], List[str], Dict[str, int]]:
    errors: List[str] = []
    warnings: List[str] = []
    stats = {"arxiv_checked": 0, "arxiv_ok": 0, "repos_checked": 0, "repos_ok": 0}

    papers: List[Dict[str, Any]] = json.loads((repo_root / "papers.json").read_text(encoding="utf-8"))
    repos: List[Dict[str, Any]] = json.loads((repo_root / "repos.json").read_text(encoding="utf-8"))

    base_headers = {"User-Agent": USER_AGENT}
    gh_headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    gh_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if gh_token:
        gh_headers["Authorization"] = f"Bearer {gh_token}"

    # 1. Verify arXiv IDs and exact title agreement
    for p in papers:
        arxiv_id = p.get("arxiv_id")
        if not arxiv_id:
            continue
        stats["arxiv_checked"] += 1
        url = f"https://arxiv.org/abs/{arxiv_id}"
        code, body = http_get(url, base_headers)
        if code == 200:
            m = re.search(r'<meta\s+name="citation_title"\s+content="([^"]+)"', body)
            if m:
                page_title = m.group(1)
                if normalize_title(page_title) != normalize_title(p.get("title", "")):
                    errors.append(
                        f"arXiv title mismatch for {arxiv_id}: catalog='{p.get('title')}' vs arXiv='{html.unescape(page_title)}'"
                    )
                else:
                    stats["arxiv_ok"] += 1
            else:
                warnings.append(f"arXiv {arxiv_id}: HTTP 200 but citation_title meta tag not found")
                stats["arxiv_ok"] += 1
        elif code in (404, 410):
            errors.append(f"arXiv {arxiv_id} returned HTTP {code}: {url}")
        else:
            warnings.append(f"arXiv {arxiv_id} transient response HTTP {code}")
        time.sleep(delay)

    # 2. Verify GitHub repositories via API
    for r in repos:
        slug = r.get("slug", "")
        if not slug:
            continue
        stats["repos_checked"] += 1
        api_url = f"https://api.github.com/repos/{slug}"
        code, _ = http_get(api_url, gh_headers)
        if code == 200:
            stats["repos_ok"] += 1
        elif code in (404, 410):
            errors.append(f"GitHub repository not found (HTTP {code}): {slug}")
        else:
            warnings.append(f"GitHub API transient response HTTP {code} for {slug}")
        time.sleep(delay)

    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate awesome-streaming-tfms catalog integrity")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--check-links", action="store_true", help="Run live arXiv title and GitHub repository checks")
    parser.add_argument("--summary-file", default=None, help="Optional Markdown file to append summary (e.g. GITHUB_STEP_SUMMARY)")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    errors, warnings = validate_offline(repo_root)
    live_stats: Dict[str, int] = {}

    if args.check_links:
        l_err, l_warn, live_stats = validate_live_links(repo_root)
        errors.extend(l_err)
        warnings.extend(l_warn)

    summary_lines = [
        "## Catalog Integrity Summary",
        "",
        f"- **Offline & schema checks:** {'PASS' if not errors else f'FAIL ({len(errors)} error(s))'}",
        f"- **Warnings:** {len(warnings)}",
    ]
    if args.check_links:
        summary_lines.append(
            f"- **arXiv title checks:** {live_stats.get('arxiv_ok', 0)}/{live_stats.get('arxiv_checked', 0)} matched"
        )
        summary_lines.append(
            f"- **GitHub repo checks:** {live_stats.get('repos_ok', 0)}/{live_stats.get('repos_checked', 0)} reachable"
        )

    if errors:
        summary_lines.extend(["", "### Errors", ""])
        summary_lines.extend([f"- {e}" for e in errors])
    if warnings:
        summary_lines.extend(["", "### Warnings", ""])
        summary_lines.extend([f"- {w}" for w in warnings])

    report = "\n".join(summary_lines) + "\n"
    print(report)

    if args.summary_file:
        with open(args.summary_file, "a", encoding="utf-8") as f:
            f.write(report)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
