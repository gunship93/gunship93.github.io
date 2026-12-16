#!/usr/bin/env python3
"""빌드된 HTML 을 검색엔진이 보는 방식으로 점검한다.

사용법: python3 scripts/seo-check.py
종료 코드 0 이면 통과, 1 이면 문제 있음.
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# 검색엔진 소유권 확인 파일(루트의 google*.html)은 지정된 한 줄만 담은 파일이라
# 사이트 페이지가 아니다. SEO 점검 대상에서 뺀다.
PAGES = sorted(
    p for p in ROOT.rglob("*.html")
    if ".git" not in p.parts and "404.html" not in p.name
    and not (p.parent == ROOT and p.name.startswith("google"))
) + [ROOT / "404.html"]

problems: list[str] = []


def attr(html: str, pattern: str) -> list[str]:
    return re.findall(pattern, html, flags=re.I | re.S)


def check(path: Path) -> None:
    rel = str(path.relative_to(ROOT))
    html = path.read_text(encoding="utf-8")
    is_404 = path.name == "404.html"

    def need(cond: bool, msg: str) -> None:
        if not cond:
            problems.append(f"{rel}: {msg}")

    need(bool(attr(html, r'<html[^>]+lang="[a-z]{2}"')), "html lang 없음")
    need(bool(attr(html, r'<meta name="viewport"')), "viewport 없음")
    title = attr(html, r"<title>(.*?)</title>")
    need(len(title) == 1 and 0 < len(title[0]) <= 70, f"title 길이/개수 문제: {title}")
    desc = attr(html, r'<meta name="description" content="(.*?)"')
    if is_404:
        need(len(desc) == 1, "description 없음")
    else:
        need(len(desc) == 1 and 20 <= len(desc[0]) <= 300, f"description 문제: {len(desc)}개")
    canon = attr(html, r'<link rel="canonical" href="(.*?)"')
    need(len(canon) == 1 and canon[0].startswith("https://"), "canonical 없음/형식 오류")
    need(len(attr(html, r'<h1[ >]')) == 1, f"h1 {len(attr(html, r'<h1[ >]'))}개")
    for prop in ("og:type", "og:title", "og:description", "og:url", "og:image",
                 "og:site_name", "og:locale"):
        need(bool(attr(html, rf'property="{prop}" content="[^"]+"')), f"{prop} 없음")
    for name in ("twitter:card", "twitter:title", "twitter:image"):
        need(bool(attr(html, rf'name="{name}" content="[^"]+"')), f"{name} 없음")
    robots = attr(html, r'<meta name="robots" content="(.*?)"')
    if is_404:
        need(bool(robots) and "noindex" in robots[0], "404 에 noindex 없음")
    else:
        need(bool(robots) and robots[0].startswith("index"), "robots 색인 허용 아님")

    # 이미지 alt (장식용 alt="" 는 허용)
    for img in attr(html, r"<img\b[^>]*>"):
        need("alt=" in img, f"alt 없는 img: {img[:70]}")

    # JSON-LD 파싱
    blocks = attr(html, r'<script type="application/ld\+json">(.*?)</script>')
    if not is_404:
        need(bool(blocks), "JSON-LD 없음")
    for block in blocks:
        try:
            data = json.loads(block.replace("<\\/", "</"))
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: JSON-LD 파싱 실패 ({exc})")
            continue
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else data
        types = {n.get("@type") for n in nodes if isinstance(n, dict)}
        if is_404:
            continue
        need("WebSite" in types, "JSON-LD WebSite 없음")
        if "/posts/" in rel:
            need("BlogPosting" in types, "JSON-LD BlogPosting 없음")
            need("BreadcrumbList" in types, "JSON-LD BreadcrumbList 없음")
            for node in nodes:
                if node.get("@type") == "BlogPosting":
                    need(bool(node.get("publisher", {}).get("logo")), "publisher.logo 없음")
                    need(bool(node.get("author")), "author 없음")
                    need(bool(node.get("datePublished")), "datePublished 없음")


for page in PAGES:
    if page.exists():
        check(page)

# sitemap / robots / rss
sm = ROOT / "sitemap.xml"
try:
    tree = ET.parse(sm)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = tree.getroot().findall("s:url", ns)
    if not urls:
        problems.append("sitemap.xml: url 없음")
    for url in urls:
        if url.find("s:loc", ns) is None:
            problems.append("sitemap.xml: loc 없는 항목")
except Exception as exc:  # noqa: BLE001
    problems.append(f"sitemap.xml 파싱 실패: {exc}")

robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
if "Sitemap: https://" not in robots:
    problems.append("robots.txt: Sitemap 지시 없음")

try:
    ET.parse(ROOT / "rss.xml")
except Exception as exc:  # noqa: BLE001
    problems.append(f"rss.xml 파싱 실패: {exc}")

if problems:
    print(f"문제 {len(problems)}건")
    for msg in problems:
        print(" -", msg)
    sys.exit(1)
print(f"통과: HTML {len(PAGES)}쪽, sitemap/rss/robots 정상")
