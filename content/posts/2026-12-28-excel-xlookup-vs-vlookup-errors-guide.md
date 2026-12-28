---
title: 엑셀 XLOOKUP VLOOKUP 차이 — #N/A·오답 오류 해결과 버전 주의점
date: "2026-12-28 20:30"
category: IT실무
tags: 엑셀XLOOKUP, VLOOKUP오류, 엑셀NA오류, 엑셀함수비교, IT실무
excerpt: 엑셀 XLOOKUP과 VLOOKUP의 차이를 공식 문서 기준으로 정리했다. VLOOKUP은 기본이 근사 일치(TRUE)이고 XLOOKUP은 기본이 정확 일치(0)다. #N/A·오답·#REF!·#VALUE!·#NAME?·#SPILL! 원인과 숫자·텍스트 불일치, 숨은 공백, 중복 키 점검 순서, Excel 2016·2019 미지원 주의점까지 담았다.
image: assets/images/excel-xlookup-vlookup-hero.webp
image_alt: 왼쪽 격자에는 한 방향 화살표가 자물쇠에 막혀 있고 오른쪽 격자에는 양방향 화살표와 돋보기가 강조된 칸을 가리키는 가운데, 책상에 앉은 사람이 두 격자를 바라보는 플랫 라인 일러스트
---

엑셀 XLOOKUP VLOOKUP 차이, 결론부터 적는다. **VLOOKUP은 기본이 근사 일치(TRUE)**이고 **XLOOKUP은 기본이 정확 일치(0)**다. 협력사 물량표를 단가표에 붙였더니 #N/A가 쏟아졌다. 범인은 4번째 인수를 비운 VLOOKUP이었다. XLOOKUP은 엑셀 2016·2019에서 못 쓴다.

## XLOOKUP과 VLOOKUP, 무엇이 다른가

| 항목 | VLOOKUP | XLOOKUP |
| --- | --- | --- |
| 구문 | VLOOKUP(찾을값, 표범위, 열번호, [일치]) | XLOOKUP(찾을값, 찾을범위, 결과범위, [없을때], [일치모드], [검색모드]) |
| 일치 기본값 | TRUE(근사) | 0(정확) |
| 조회 방향 | 맨 왼쪽 열에서 오른쪽으로만 | 양방향 |
| 못 찾으면 | #N/A | #N/A(4번째 인수로 지정값) |
| 지원 버전 | Excel 2016 포함 이전 | Microsoft 365·2021·2024·웹용 |

VLOOKUP은 찾을 값이 표 맨 왼쪽 열에 있어야 하고, 가져올 값은 열 번호로 센다. 열을 끼우면 숫자가 어긋난다. XLOOKUP은 찾을 범위와 결과 범위를 따로 골라 반환 열이 왼쪽에 있어도 되고, 두 열을 한 수식으로 뽑는다.

## 기본값 하나가 오답을 만든다

VLOOKUP의 네 번째 인수를 빼면 TRUE, 즉 근사 일치로 돈다. 첫 열이 오름차순 정렬됐다고 가정하고 가장 가까운 값을 찾는다. 정렬이 안 된 표에서는 값이 있는데도 #N/A가 나거나 옆 항목의 단가를 그럴듯하게 가져온다. **정확히 일치시키려면 FALSE 또는 0을 직접 적어야 한다.**

XLOOKUP은 1~3번 인수만 넣어도 match_mode 기본값 0(정확 일치)으로 돈다. 못 찾을 때 보여줄 값은 4번째 인수 if_not_found에 적는다. `=XLOOKUP(A2,$A$2:$A$500,$D$2:$D$500,"없음")`이 그 예다. 5번째 일치모드는 0 정확, -1 다음 작은 값, 1 다음 큰 값, 2 와일드카드다. 6번째 검색모드의 2·-2는 정렬을 전제로 한 이진 검색이라 어긋나면 오답이 나온다.

![정렬된 계단 모양 격자와 한 칸이 강조된 격자를 양팔 저울에 올려 비교한 일러스트](/assets/images/excel-lookup-exact-match-default.webp)

> **꼭 확인** XLOOKUP은 Microsoft 365, Excel 2021·2024, 웹용 Excel에만 있다. Excel 2016·2019에는 함수가 없어, 최신 파일을 구버전에서 열면 수식을 건드리는 순간 #NAME?이 난다. 협력사·현장 PC로 보낼 표는 VLOOKUP(FALSE)이 안전하다.

## 오류 증상별 원인과 점검 순서

| 증상 | 흔한 원인 | 먼저 볼 것 |
| --- | --- | --- |
| #N/A | 값 없음, 근사 일치인데 정렬 안 됨, 숫자·텍스트 불일치, 공백 | ISTEXT·ISNUMBER, TRIM |
| 오답 | VLOOKUP 4번 인수 생략, XLOOKUP search_mode 2 | FALSE(0), 정렬 확인 |
| #REF! | 열 번호가 표 열 수보다 큼, 열 삭제 | 열 번호 다시 세기 |
| #VALUE! | 열 번호가 1보다 작음 | 1 이상인지 확인 |
| #NAME? | 함수 이름 오타, XLOOKUP 미지원 버전, 이름 정의 오류 | 따옴표·버전 확인 |
| #SPILL! | 결과 범위가 여러 칸인데 옆 칸이 막힘, VLOOKUP에 A:A | 막는 셀 비우기, @ 붙이기 |

점검 순서는 이렇다.

- **형식**: `=ISTEXT(A2)`가 TRUE면 텍스트다. `=ISNUMBER(A2)`로 확인하고, 텍스트면 선택하여 붙여넣기 '값'이나 텍스트 나누기로 바꾼다.
- **숨은 공백**: TRIM은 ASCII 공백(32)만 지운다. 웹에서 복사한 공백(160)은 `=TRIM(SUBSTITUTE(A2,CHAR(160)," "))`로 먼저 바꾼다.
- **중복 키**: `=COUNTIF($A$2:$A$500,A2)`가 1보다 크면 같은 값이 여러 행이다. 두 함수는 첫 일치만 돌려주니 어느 행이 맞는지 먼저 정리한다.
- **여러 칸 결과**: 결과 범위를 두 열 이상 잡았는데 옆 칸이 비어 있지 않으면 #SPILL!이 난다. 막는 셀을 비우거나 한 열로 줄인다.

![격자 위 돋보기와 금 간 강조 칸, 체크표 카드, 유령 같은 공백, 똑같은 열쇠 두 개, 빗자루를 그린 오류 점검 일러스트](/assets/images/excel-lookup-error-checklist.webp)

> **꼭 확인** IFERROR는 #N/A뿐 아니라 #REF!, #VALUE!, #NAME?까지 전부 지정값으로 덮는다. 범위를 잘못 잡은 오류까지 '없음'으로 보여 틀린 줄 모르고 지나친다. 못 찾은 경우만 가리려면 IFNA나 XLOOKUP 4번째 인수를 쓰고, #NAME? 같은 구문 오류는 숨기지 말고 고친다.

## 자주 묻는 질문

**Q. XLOOKUP이 편한데 VLOOKUP을 써야 할 때는?**
받을 사람이 Excel 2016·2019를 쓸 때다. 버전을 모르면 VLOOKUP(FALSE)이 무난하다.

**Q. XLOOKUP 4번째 인수와 IFNA는 다른가?**
둘 다 #N/A일 때만 지정값을 돌려준다. #REF! 같은 오류는 그대로 보인다.

**Q. #N/A를 IFERROR로 감싸도 되나?**
오류를 다 숨기므로 권하지 않는다. IFNA로 #N/A만 바꾸고 #NAME? 같은 오류는 고친다.

엑셀 표를 AI에 맡기는 법은 [클로드 시트 무료 사용법, 엑셀 코파일럿 변경 내용 검토](/posts/claude-sheets-excel-copilot-review-edits/)에, 반복 작업 자동화 순서는 [반복 업무 자동화 순서](/posts/repeat-work-automation-order/)에 정리했다.

출처
- [XLOOKUP 함수](https://support.microsoft.com/ko-kr/excel/functions/xlookup-function)
- [VLOOKUP 함수](https://support.microsoft.com/ko-kr/excel/functions/vlookup-function)
- [IFERROR 함수](https://support.microsoft.com/ko-kr/excel/functions/iferror-function)
- [IFNA 함수](https://support.microsoft.com/ko-kr/excel/functions/ifna-function)
- [#N/A 오류 수정](https://support.microsoft.com/ko-kr/excel/how-to-correct-a-n-a-error)
- [#NAME? 오류 수정](https://support.microsoft.com/ko-kr/excel/how-to-correct-a-name-error)
- [#SPILL! 오류 수정](https://support.microsoft.com/ko-kr/excel/how-to-correct-a-spill-error)
- [TRIM 함수](https://support.microsoft.com/ko-kr/excel/functions/trim-function)
- [SUBSTITUTE 함수](https://support.microsoft.com/ko-kr/excel/functions/substitute-function)
- [COUNTIF 함수](https://support.microsoft.com/ko-kr/excel/get-started/use-the-countif-function-in-microsoft-excel)
