# 건섭의 실무 노트

`https://gunship93.github.io/` — AI·업무자동화·IT 실무 기록 블로그.

정적 HTML을 손으로 고치지 않습니다. `content/posts/*.md` 에 글을 쓰고 빌드 스크립트를 돌리면
홈, 글 페이지, 카테고리 페이지, sitemap, RSS가 함께 갱신됩니다.

## 구조

```
content/
  site.json              사이트 제목·설명·저자·base_url·카테고리 슬러그
  posts/
    2026-12-15-slug.md   글 원본 (frontmatter + 마크다운)
scripts/
  build.py               빌드 스크립트 (표준 라이브러리만 사용)
assets/
  css/style.css          스타일 (빌드가 건드리지 않음)
  images/                글 이미지, favicon, og-default.jpg
index.html               ← 아래 파일은 모두 build.py 산출물
posts/<slug>/index.html
category/<slug>/index.html
page/<n>/index.html
about.html  privacy.html  contact.html  404.html
robots.txt  sitemap.xml  rss.xml  .nojekyll
```

## 새 글 쓰기

1. `content/posts/YYYY-MM-DD-영문-슬러그.md` 파일을 만든다. (파일 이름의 날짜는 참고용이고 실제 날짜는 `date` 값을 쓴다.)
2. 아래 형식으로 frontmatter를 채우고 본문을 쓴다.

```markdown
---
title: 글 제목
date: 2026-12-16 20:30
category: 업무자동화
tags: 업무자동화, 생산성
excerpt: 목록과 검색 결과에 나갈 두세 문장 요약.
image: assets/images/글-이미지.webp
image_alt: 이미지 설명 (접근성·SEO용)
---

본문...
```

- `slug` 를 직접 지정할 수 있다. 없으면 파일 이름에서 날짜 접두어를 뗀 부분을 쓴다.
- `thumb` 를 지정하면 목록 썸네일을 따로 쓸 수 있다. 없으면 `이미지이름-thumb.webp` 가 있으면 그걸 쓰고, 없으면 `image` 를 쓴다.
- `draft: true` 면 빌드에서 빠진다.
- 지원 문법: 제목, 문단, 목록, 표, 인용, 코드 블록, 이미지, 링크, 굵게/기울임/취소선, `---`.

3. 빌드하고 확인한다.

```bash
python3 scripts/build.py          # 빌드
python3 scripts/build.py --check  # 파일을 쓰지 않고 검증만
python3 scripts/seo-check.py      # 검색엔진 관점 점검(title·description·canonical·h1·JSON-LD·sitemap)
```

4. 올린다. (빌드 + 커밋 + 푸시 한 번에)

```bash
./scripts/publish.sh "post: 글 제목"
```

## 이미지 규칙

- 파일 이름은 내용을 설명하는 영문 케밥 표기 (`repeat-work-automation-workflow.webp`). `img1.png` 금지.
- 폭 1600px 이하 WebP, 100KB 안쪽을 권장. 목록용 썸네일은 `-thumb.webp` 로 760px.
- 생성한 원본(PNG/JPG)은 아래 스크립트로 규격에 맞춰 줄인다. 본 이미지와 썸네일이 함께 만들어진다.

```bash
python3 scripts/prepare-image.py <원본.png> <슬러그>
# -> assets/images/<슬러그>.webp, assets/images/<슬러그>-thumb.webp
```
- 모든 이미지에 `alt` 를 넣는다. frontmatter의 `image_alt` 가 본문 상단 이미지에 들어간다.

## 검색(SEO) 설정

빌드 스크립트가 모든 페이지에 아래를 자동으로 넣는다. 글마다 손으로 넣을 것은 없다.

- `<title>`, `meta description`, `link rel=canonical`, `meta name=robots`
- Open Graph(`og:*`, 이미지 width/height/alt 포함)와 Twitter 카드
- 글 페이지 `article:published_time`·`article:modified_time`·`article:section`·`article:tag`
- JSON-LD: 홈 `WebSite`+`Person`+`Blog`, 글 `BlogPosting`+`BreadcrumbList`, 카테고리 `CollectionPage`,
  소개/정책 페이지 `WebPage`/`AboutPage`, 모든 글의 `publisher.logo`
- sitemap.xml(`lastmod` 포함), rss.xml, robots.txt(Googlebot·Yeti·Daum + Sitemap 줄)

`content/site.json` 에서 조정하는 값:

| 키 | 쓰임 |
| --- | --- |
| `logo` | 구조화 데이터 `publisher.logo` (기본 `assets/images/logo.png`) |
| `google_site_verification` | 구글 서치콘솔 HTML 태그 방식의 `content` 값 |
| `naver_site_verification` | 네이버 서치어드바이저 HTML 태그 방식의 `content` 값 |
| `bing_site_verification` | (선택) `msvalidate.01` |

값이 빈 문자열이면 해당 meta 태그는 출력되지 않는다. 검색엔진 소유확인 코드를 받으면
`site.json` 의 해당 키에 넣고 `./scripts/publish.sh "chore: 검색엔진 소유확인 태그"` 로 올리면 된다.

글 frontmatter 의 `updated: YYYY-MM-DD` 를 쓰면 `dateModified` 와 sitemap `lastmod` 에 반영된다.

## 배포

GitHub Pages, `main` 브랜치 루트(`/`)를 그대로 서빙한다. Jekyll 처리를 끄기 위해 `.nojekyll` 이 생성된다.
`main` 에 푸시하면 1~2분 안에 반영된다.
