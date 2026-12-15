#!/bin/sh
# 빌드 -> 커밋 -> 푸시를 한 번에. 매일 새 글을 올리는 자동화에서 쓴다.
# 사용법: ./scripts/publish.sh "post: 글 제목"
set -e
cd "$(dirname "$0")/.."

MSG="${1:-post: 새 글}"

python3 scripts/build.py

if [ -z "$(git status --porcelain)" ]; then
  echo "변경 사항 없음 — 커밋/푸시 생략"
  exit 0
fi

git add -A
git commit -q -m "$MSG"
git push -q origin main
echo "푸시 완료: $MSG"
