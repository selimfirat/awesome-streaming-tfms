#!/usr/bin/env python3
"""
Generic catalog integrity validator for awesome-research-engine repositories.

Checks:
1. Offline schema and cross-file consistency across papers.json, repos.json,
   papers.bib, and README.md (including header badge counts and prose checks).
2. Optional live link verification (--check-links): verifies arXiv landing
   pages and compares arXiv citation_title metadata against papers.json,
   verifies GitHub repository availability, and verifies benchmark URLs.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

USER_AGENT = "Mozilla/5.0 (compatible; awesome-research-engine-ci/1.0)"


def normalize_title(text: str) -> str:
    text = html.unescape(text or "")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"\(extended version\)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return re.sub(r"\s+", " ", text).strip()


def titles_match(catalog_title: str, arxiv_title: str) -> bool:
    nc = normalize_title(catalog_title)
    na = normalize_title(arxiv_title)
    if not nc or not na:
        return False
    if nc == na or nc in na or na in nc:
        return True
    tc = {w for w in nc.split() if len(w) > 2}
    ta = {w for w in na.split() if len(w) > 2}
    if not tc or not ta:
        return False
    overlap = len(tc & ta)
    if (overlap / max(len(tc), len(ta))) >= 0.72:
        return True
    # Allow minor publisher edits (e.g. reordered/added function words) when >=85% of the shorter title is covered
    if min(len(tc), len(ta)) >= 4 and (overlap / min(len(tc), len(ta))) >= 0.85 and (overlap / max(len(tc), len(ta))) >= 0.60:
        return True
    return False


AI_TELL_PATTERNS = [
    r"\bdelve(?:s|d|ing)?\b",
    r"\bunderscore(?:s|d|ing)?\b",
    r"\bintricate\b",
    r"\btapestry\b",
    r"\btestament\b",
    r"\bpivotal\b",
    r"\bshowcase(?:s|d|ing)?\b",
    r"\bfoster(?:s|ed|ing)?\b",
    r"\bseamless(?:ly)?\b",
    r"\bgroundbreaking\b",
    r"\brevolutioniz(?:e|es|ed|ing)\b",
    r"\bpaves the way\b",
    r"\bsheds light\b",
    r"\bparamount importance\b",
    r"\bbridges the gap\b",
    r"\bin recent years\b",
    r"\bit is worth noting\b",
]


def _check_prose_hygiene(label: str, text: str, warnings: List[str]) -> None:
    if "\u2014" in text:
        warnings.append(f"{label}: contains em-dash (academic-humanizer rule)")
    for pat in AI_TELL_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            warnings.append(f"{label}: AI-tell phrase '{m.group(0)}' (academic-humanizer rule)")


def _extract_benchmark_urls(readme_text: str) -> List[Tuple[str, str]]:
    """Extract (name, url) pairs from the '## Datasets & Benchmarks' table in README.md."""
    m = re.search(r"^## Datasets & .*?Benchmarks\s*\n(.*?)(?=^## |\Z)", readme_text, flags=re.MULTILINE | re.DOTALL)
    if not m:
        return []
    out: List[Tuple[str, str]] = []
    for name, url in re.findall(r"\|\s*\[\*\*([^\]]+)\*\*\]\((https?://[^)]+)\)\s*\|", m.group(1)):
        out.append((name.strip(), url.strip()))
    return out


def validate_offline(repo_root: Path, category_rules: Optional[Dict[str, Any]] = None) -> Tuple[List[str], List[str]]:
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

    if category_rules is None:
        sib_cfg = repo_root.parent.parent / "lists" / f"{repo_root.name}.json"
        if sib_cfg.exists():
            try:
                category_rules = json.loads(sib_cfg.read_text(encoding="utf-8")).get("category_rules") or {}
            except Exception:
                category_rules = {}
    category_rules = category_rules or {}

    seen_keys = set()
    seen_norm_titles: Dict[str, str] = {}
    seen_pub_dois: Dict[str, str] = {}
    req_paper_fields = ("key", "title", "authors", "year", "citations", "url", "category", "summary")
    for idx, item in enumerate(papers):
        k = item.get("key")
        if not k:
            errors.append(f"papers.json[{idx}]: missing 'key'")
            continue
        if k in seen_keys:
            errors.append(f"papers.json: duplicate key '{k}'")
        seen_keys.add(k)
        nt = normalize_title(item.get("title", ""))
        if nt:
            if nt in seen_norm_titles:
                errors.append(f"papers.json: duplicate normalized title '{item.get('title')}' ({seen_norm_titles[nt]} vs {k})")
            else:
                seen_norm_titles[nt] = k
        pdoi = (item.get("doi") or "").strip().lower()
        if pdoi and not pdoi.startswith("10.48550/arxiv."):
            if pdoi in seen_pub_dois:
                errors.append(f"papers.json: duplicate publisher DOI '{pdoi}' ({seen_pub_dois[pdoi]} vs {k})")
            else:
                seen_pub_dois[pdoi] = k
        for field in req_paper_fields:
            if field not in item or item[field] is None or item[field] == "":
                errors.append(f"papers.json[{k}]: missing or empty '{field}'")
        _check_prose_hygiene(f"papers.json[{k}]", item.get("summary") or "", warnings)
        cat_rule = category_rules.get(item.get("category") or "") or {}
        blob_cat = f"{item.get('title') or ''} {item.get('summary') or ''}"
        for ex_pat in cat_rule.get("exclude") or []:
            if re.search(ex_pat, blob_cat, flags=re.IGNORECASE):
                warnings.append(f"papers.json[{k}]: title/summary trips exclude rule for category '{item.get('category')}'")
        if item.get("title") and item["title"] not in readme_text:
            errors.append(f"README.md missing paper title for '{k}': {item['title']}")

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
        if item.get("category") == "Paper Implementations":
            if not item.get("paper_name") or not item.get("paper_url"):
                warnings.append(f"repos.json[{slug}]: Paper Implementation missing paper_name or paper_url")
            if not item.get("paper_key"):
                warnings.append(f"repos.json[{slug}]: Paper Implementation has no matching paper in papers.json")

    bib_entries = re.findall(r"^@[a-zA-Z]+\{", bib_text, flags=re.MULTILINE)
    if len(bib_entries) != len(papers):
        errors.append(f"papers.bib has {len(bib_entries)} entries, expected {len(papers)} from papers.json")

    m_papers = re.search(r"img\.shields\.io/badge/papers-(\d+)-", readme_text)
    if not m_papers or int(m_papers.group(1)) != len(papers):
        errors.append(f"README.md papers badge mismatch (badge={m_papers.group(1) if m_papers else 'missing'}, papers.json={len(papers)})")

    m_repos = re.search(r"img\.shields\.io/badge/repos-(\d+)-", readme_text)
    if not m_repos or int(m_repos.group(1)) != len(repos):
        errors.append(f"README.md repos badge mismatch (badge={m_repos.group(1) if m_repos else 'missing'}, repos.json={len(repos)})")

    _check_prose_hygiene("README.md", readme_text, warnings)

    # Validate SEO / AEO artifacts when present
    llms_path = repo_root / "llms.txt"
    llms_full_path = repo_root / "llms-full.txt"
    jsonld_path = repo_root / "catalog.jsonld"
    if llms_path.exists():
        llms_text = llms_path.read_text(encoding="utf-8")
        if not llms_text.strip().startswith("# "):
            errors.append("llms.txt must start with a Markdown H1 title")
        if "llms-full.txt" not in llms_text:
            warnings.append("llms.txt does not link to llms-full.txt")
    if llms_full_path.exists():
        full_text = llms_full_path.read_text(encoding="utf-8")
        for item in papers:
            if item.get("title") and item["title"] not in full_text:
                errors.append(f"llms-full.txt missing paper title: {item['title']}")
    if jsonld_path.exists():
        try:
            graph_doc = json.loads(jsonld_path.read_text(encoding="utf-8"))
            nodes = graph_doc.get("@graph", [])
            n_articles = sum(1 for n in nodes if n.get("@type") == "ScholarlyArticle")
            n_software = sum(1 for n in nodes if n.get("@type") == "SoftwareSourceCode")
            if n_articles != len(papers):
                errors.append(f"catalog.jsonld has {n_articles} ScholarlyArticle nodes, expected {len(papers)}")
            if n_software != len(repos):
                errors.append(f"catalog.jsonld has {n_software} SoftwareSourceCode nodes, expected {len(repos)}")
        except Exception as exc:
            errors.append(f"catalog.jsonld invalid JSON: {exc}")

    return errors, warnings


def http_get(url: str, headers: Dict[str, str], timeout: int = 15) -> Tuple[int, str]:
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read(65536).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return 0, ""


def validate_live_links(repo_root: Path, delay: float = 0.25) -> Tuple[List[str], List[str], Dict[str, int]]:
    errors: List[str] = []
    warnings: List[str] = []
    stats = {
        "arxiv_checked": 0,
        "arxiv_ok": 0,
        "repos_checked": 0,
        "repos_ok": 0,
        "benchmarks_checked": 0,
        "benchmarks_ok": 0,
        "dois_checked": 0,
        "dois_ok": 0,
    }

    papers: List[Dict[str, Any]] = json.loads((repo_root / "papers.json").read_text(encoding="utf-8"))
    repos: List[Dict[str, Any]] = json.loads((repo_root / "repos.json").read_text(encoding="utf-8"))
    readme_text = (repo_root / "README.md").read_text(encoding="utf-8")

    base_headers = {"User-Agent": USER_AGENT}
    gh_headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    gh_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if gh_token:
        gh_headers["Authorization"] = f"Bearer {gh_token}"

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
                if not titles_match(p.get("title", ""), page_title):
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

    for r in repos:
        slug = r.get("slug", "")
        if not slug:
            continue
        stats["repos_checked"] += 1
        code, body = http_get(f"https://api.github.com/repos/{slug}", gh_headers)
        if code == 200:
            stats["repos_ok"] += 1
            try:
                repo_obj = json.loads(body)
                full_name = (repo_obj.get("full_name") or "").strip()
                if full_name and full_name.lower() != slug.lower():
                    warnings.append(f"GitHub repository '{slug}' redirected to canonical slug '{full_name}'")
                # Verify linked paper implementation has basic title/arXiv/DOI/short_name overlap
                pkey = r.get("paper_key")
                if pkey and r.get("category") == "Paper Implementations":
                    p_obj = next((pp for pp in papers if pp.get("key") == pkey), None)
                    if p_obj:
                        rblob = f"{full_name} {repo_obj.get('description') or ''}".lower()
                        aid = (p_obj.get("arxiv_id") or "").lower()
                        pdoi = (p_obj.get("doi") or "").lower()
                        p_toks = {w for w in normalize_title(f"{p_obj.get('short_name') or ''} {p_obj.get('title') or ''}").split() if len(w) > 3}
                        r_toks = set(normalize_title(rblob).split())
                        matched = bool((aid and aid in rblob) or (pdoi and pdoi in rblob) or (p_toks & r_toks))
                        if not matched:
                            import base64
                            rc_code, rc_body = http_get(f"https://api.github.com/repos/{slug}/readme", gh_headers)
                            if rc_code == 200:
                                rtxt = base64.b64decode(json.loads(rc_body).get("content", "")).decode("utf-8", errors="ignore")[:8000].lower()
                                r_toks |= set(normalize_title(rtxt).split())
                                matched = bool((aid and aid in rtxt) or (pdoi and pdoi in rtxt) or (p_toks & r_toks))
                        if not matched:
                            warnings.append(f"GitHub repository '{slug}' has no title/arXiv/DOI overlap with linked paper '{p_obj.get('title')}'")
            except Exception:
                pass
        elif code in (404, 410):
            errors.append(f"GitHub repository not found (HTTP {code}): {slug}")
        else:
            warnings.append(f"GitHub API transient response HTTP {code} for {slug}")
        time.sleep(delay)

    for b_name, b_url in _extract_benchmark_urls(readme_text):
        stats["benchmarks_checked"] += 1
        code, _ = http_get(b_url, base_headers)
        if (200 <= code < 400) or (code == 403 and "doi.org/" in b_url.lower()):
            stats["benchmarks_ok"] += 1
        elif code in (404, 410):
            errors.append(f"Benchmark '{b_name}' returned HTTP {code}: {b_url}")
        else:
            warnings.append(f"Benchmark '{b_name}' transient response HTTP {code}: {b_url}")
        time.sleep(delay)


    for p in papers:
        raw_doi = (p.get("doi") or "").strip()
        if not raw_doi or raw_doi.lower().startswith("10.48550/arxiv."):
            continue
        stats["dois_checked"] += 1
        code, body = http_get(f"https://doi.org/api/handles/{raw_doi}", base_headers)
        if code == 200:
            try:
                rc = json.loads(body).get("responseCode")
                if rc == 1:
                    stats["dois_ok"] += 1
                elif rc == 100:
                    errors.append(f"DOI not found in Handle registry: {raw_doi}")
                else:
                    warnings.append(f"DOI {raw_doi} returned Handle responseCode={rc}")
            except Exception:
                stats["dois_ok"] += 1
        elif code in (404, 410):
            errors.append(f"DOI not found (HTTP {code}): {raw_doi}")
        else:
            warnings.append(f"DOI Handle API transient response HTTP {code} for {raw_doi}")
        time.sleep(delay * 0.5)

    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate awesome-list catalog integrity")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--check-links", action="store_true", help="Run live arXiv title, GitHub repo, and benchmark checks")
    parser.add_argument("--summary-file", default=None, help="Optional Markdown file to append summary")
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
        summary_lines.append(f"- **arXiv title checks:** {live_stats.get('arxiv_ok', 0)}/{live_stats.get('arxiv_checked', 0)} matched")
        summary_lines.append(f"- **GitHub repo checks:** {live_stats.get('repos_ok', 0)}/{live_stats.get('repos_checked', 0)} reachable")
        if live_stats.get("benchmarks_checked", 0):
            summary_lines.append(f"- **Benchmark URL checks:** {live_stats.get('benchmarks_ok', 0)}/{live_stats.get('benchmarks_checked', 0)} reachable")
        if live_stats.get("dois_checked", 0):
            summary_lines.append(f"- **DOI resolution checks:** {live_stats.get('dois_ok', 0)}/{live_stats.get('dois_checked', 0)} resolved")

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
