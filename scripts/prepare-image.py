#!/usr/bin/env python3
"""생성한 이미지를 블로그 규격으로 줄인다.

사용법:
    python3 scripts/prepare-image.py <원본.png|jpg> <슬러그>

결과:
    assets/images/<슬러그>.webp        폭 1600px, 품질 82
    assets/images/<슬러그>-thumb.webp  폭 760px, 목록 카드용

frontmatter 에는 이렇게 적는다.
    image: assets/images/<슬러그>.webp
    image_alt: 이미지 설명
(-thumb 파일은 빌드 스크립트가 자동으로 찾아 쓴다.)
"""

import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow 가 필요합니다: pip install pillow")

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "images"


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("사용법: python3 scripts/prepare-image.py <원본이미지> <슬러그>")
    src_path = Path(sys.argv[1])
    slug = sys.argv[2].strip()
    if not src_path.exists():
        sys.exit(f"원본 파일이 없습니다: {src_path}")
    if not slug:
        sys.exit("슬러그가 비어 있습니다.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    src = Image.open(src_path).convert("RGB")

    main_img = src.resize((1600, round(src.height * 1600 / src.width)), Image.LANCZOS)
    main_out = OUT_DIR / f"{slug}.webp"
    main_img.save(main_out, "WEBP", quality=82, method=6)

    thumb = src.resize((760, round(src.height * 760 / src.width)), Image.LANCZOS)
    thumb_out = OUT_DIR / f"{slug}-thumb.webp"
    thumb.save(thumb_out, "WEBP", quality=78, method=6)

    for p in (main_out, thumb_out):
        print(f"{p.relative_to(ROOT)}  {p.stat().st_size / 1024:.0f}KB")


if __name__ == "__main__":
    main()
