---
title: 구글 시트 앱스 스크립트 자동화 설정법 — 트리거·속도 최적화·실수 5가지
date: "2026-12-31 20:30"
category: 업무자동화
tags: 구글시트자동화, Apps Script, 앱스스크립트, 트리거, 업무자동화
excerpt: 구글 시트 앱스 스크립트 자동화는 확장 프로그램 > Apps Script에서 코드를 붙이고 설치형 트리거를 거는 3단계면 된다. 단순 트리거는 30초 제한에 메일 발송 불가, 개인 Gmail은 하루 메일 수신자 100명·트리거 실행 총 90분, 스크립트 1회 실행은 6분이 한도다.
image: assets/images/google-sheets-apps-script-automation-hero.webp
image_alt: 책상 위 노트북 화면에 구글 시트 같은 격자가 있고 왼쪽에 코드 창, 위에 시계와 톱니바퀴, 오른쪽 위로 코랄색 종이비행기가 날아가는 모습을 그린 플랫 라인 일러스트
---

구글 시트 앱스 스크립트 자동화 설정법은 **확장 프로그램 → Apps Script → 설치형 트리거** 세 단계면 끝난다. `onEdit` 같은 단순 트리거는 **30초 제한**에 메일 발송도 못 한다. 개인 Gmail은 **하루 메일 수신자 100명·트리거 실행 90분**, 1회 실행은 **6분**이 한도다(12월 31일 공식 문서 기준).

## 구글 시트 앱스 스크립트 편집기 여는 법

시트 메뉴 `확장 프로그램` → `Apps Script`를 누르면 시트에 바인딩된(bound) 편집기가 열린다. `SpreadsheetApp.getActiveSheet()`로 지금 시트를 그냥 잡는다. 저장(Ctrl+S) 후 `실행`을 누르면 첫 실행에 권한 승인 창이 뜬다.

## 예제 1 — getValues()·setValues()로 한 번에 읽고 쓰기

A열 업무, B열 마감일, C열 상태 표를 기준으로 한다. 한 칸씩 읽고 쓰지 말고 `getDataRange().getValues()`로 2차원 배열을 한 번에 받고 `setValues()`로 한 번에 돌려쓴다.

```javascript
// 시트: A 업무, B 마감일, C 상태 → D열에 지연 표시
function checkOverdue() {
  const sheet = SpreadsheetApp.getActiveSheet();
  const data = sheet.getDataRange().getValues();      // 한 번에 읽기
  const today = new Date();
  const out = data.map((row, i) => {
    if (i === 0) return ['지연'];                     // 헤더 행
    const late = row[2] !== '완료' && row[1] instanceof Date && row[1] < today;
    return [late ? '지연' : ''];
  });
  sheet.getRange(1, 4, out.length, 1).setValues(out); // 한 번에 쓰기
}
```

공식 가이드에선 10,000칸을 한 칸씩 칠하면 70초, 배열로 쓰면 1초라 한다.

## 예제 2 — 하루 한 번 마감 알림 메일 보내기

24시간 안에 마감인 업무만 골라 메일로 보낸다. `slice(1)`로 헤더 행을 빼는 게 포인트다.

```javascript
function sendDeadlineMail() {
  const sheet = SpreadsheetApp.getActiveSheet();
  const rows = sheet.getDataRange().getValues().slice(1); // 헤더 1행 제외
  const now = new Date();
  const soon = rows.filter(r => {
    if (r[2] === '완료' || !(r[1] instanceof Date)) return false;
    const h = (r[1] - now) / 3600000;
    return h > 0 && h <= 24;
  });
  if (soon.length === 0) return;
  const body = soon.map(r => `${r[0]} — ${Utilities.formatDate(r[1], 'Asia/Seoul', 'M월 d일 HH:mm')}`).join('\n');
  GmailApp.sendEmail('me@gmail.com', `[마감 알림] 24시간 내 ${soon.length}건`, body);
}
```

편집기 왼쪽 `트리거` → `트리거 추가`에서 함수 `sendDeadlineMail`, 이벤트 소스 `시간 기반` → `일 타이머` → `오전 8시~9시`를 고르고 저장한다.

## 트리거 종류 비교 — 메일·외부 API는 설치형만

| 구분 | 대표 예 | 메일·외부 API | 제한 |
| --- | --- | --- | --- |
| 단순 트리거 | `onOpen(e)`, `onEdit(e)` | 불가 | 30초 |
| 설치형 트리거 | 열기·편집·변경(화면 등록) | 가능 | 1회 6분 |
| 시간 기반 | 매분~매월, 지정 시각 | 가능 | 1회 6분 |
| 폼 제출 | `e.namedValues`·`e.values` | 가능 | 1회 6분 |

![네 개의 둥근 카드가 점선으로 이어져 번개·시계와 톱니·봉투와 종이비행기·체크리스트가 놓인 일러스트](/assets/images/google-sheets-apps-script-trigger-types-comparison.webp)

단순 트리거는 인증 없이 돌아 인증이 필요한 서비스를 못 부른다. `GmailApp.sendEmail()`은 권한이 필요한데 `onEdit`에서 부르면 실패한다. 설치형 트리거는 **항상 만든 사람 계정으로** 돌아서 동료가 고쳐도 내 계정으로 메일이 나간다.

> **꼭 확인** `e.value`·`e.oldValue`는 편집 범위가 한 칸일 때만 들어온다. `setValue()`로 셀을 바꿔도 `onEdit`은 다시 안 돈다. 메일은 `onEdit`에 몰지 말고 설치형 트리거로 떼자.

## 구글 시트 앱스 스크립트 할당량 — 개인 Gmail과 Workspace 차이

| 항목 | 개인 Gmail | Google Workspace |
| --- | --- | --- |
| 스크립트 1회 실행 | 6분 | 6분 |
| 트리거 하루 총 실행 | 90분 | 6시간 |
| 메일 수신자 / 일 | 100명 | 1,500명(같은 도메인 2,000명) |
| 외부 API(UrlFetch) / 일 | 20,000회 | 100,000회 |
| 트리거 개수 | 사용자당 스크립트 20개 | 20개 |

![모래시계와 게이지, 봉투 더미, 체크박스 다섯 개가 든 체크리스트, 달력이 나란히 놓인 할당량 일러스트](/assets/images/google-sheets-apps-script-quota-limits-checklist.webp)

할당량은 사용자 1명 기준, 첫 요청 뒤 24시간마다 초기화된다. 넘으면 예외를 던지고 멈춘다. 남은 메일 한도는 `MailApp.getRemainingDailyQuota()`로 본다.

> **꼭 확인** 회사 Workspace 계정은 1,500명·6시간으로 늘지만, 관리자가 관리 콘솔 `API 제어 > 앱 액세스 제어`에서 앱을 차단하면 혼자 못 뚫고 관리자만 풀 수 있다.

## 처음 실행할 때 뜨는 '확인하지 않은 앱' 경고

처음 실행이나 트리거 저장 때 권한 승인 창이 뜬다. 개인 Gmail은 "이 앱은 Google에서 확인하지 않았습니다" 경고가 먼저 날 수 있다. `고급` → `안전하지 않음으로 이동`(Advanced → Go to unsafe) → `허용`을 누르면 된다. 같은 Workspace 도메인 안에서 만든 스크립트는 이 경고 없이 승인된다.

## 자주 하는 실수 5가지

- **시트명 공백·오타**: `getSheetByName('할일')`에서 이름·띄어쓰기 하나만 달라도 `null`이 온다. `getActiveSheet()`를 쓰거나 탭 이름을 복사한다.
- **헤더 1행 포함**: `getValues()`에는 제목 행도 들어간다. `slice(1)` 없이 돌리면 헤더를 마감일로 비교한다.
- **2차원 배열 크기 불일치**: `setValues()`의 값은 `[행][열]` 배열이고 범위 크기와 같아야 한다. 한 열이어도 `[[값], [값]]`처럼 행마다 싼다.
- **저장 없이 실행**: Ctrl+S 없이 실행하면 저장돼 있던 이전 코드가 돈다. 트리거도 저장본을 실행한다.
- **시간 트리거 지연 오해**: 오전 9시로 걸어도 9~10시 사이 아무 때나 돈다(그 뒤 매일 같은 시각 유지).

## 자주 묻는 질문

**Q. 앱스 스크립트는 무료인가?**
네, 구글 계정만 있으면 편집기·실행·트리거가 무료다. 대신 개인 Gmail은 하루 메일 100명·트리거 90분에서 막힌다.

**Q. 코딩을 몰라도 되나?**
위 코드를 붙이고 시트 이름·열 위치만 맞추면 된다. 에러가 나면 편집기 위 `실행 로그`에서 멈춘 줄을 본다.

**Q. 엑셀 VBA와 뭐가 다른가?**
VBA는 내 PC 엑셀 파일을 다루고, 앱스 스크립트는 구글 서버에서 돌며 시트·Gmail·드라이브를 바로 부른다. 대신 1회 6분 제한이 있다.

노코드 툴 비교는 [Zapier·Make·n8n·IFTTT 무료 한도 비교](/posts/zapier-make-n8n-ifttt-free-limit-comparison/), 자동화 순서는 [반복 업무 자동화 순서](/posts/repeat-work-automation-order/)에 정리했다.

출처
- [Google Sheets 가이드](https://developers.google.com/apps-script/guides/sheets)
- [Quotas(할당량)](https://developers.google.com/apps-script/guides/services/quotas)
- [Simple Triggers](https://developers.google.com/apps-script/guides/triggers)
- [Installable Triggers](https://developers.google.com/apps-script/guides/triggers/installable)
- [Event Objects](https://developers.google.com/apps-script/guides/triggers/events)
- [Best Practices](https://developers.google.com/apps-script/guides/support/best-practices)
- [Authorization(권한)](https://developers.google.com/apps-script/guides/services/authorization)
- [Troubleshoot auth(Advanced > unsafe)](https://developers.google.com/apps-script/api/troubleshoot-authentication-authorization)
- [GmailApp.sendEmail](https://developers.google.com/apps-script/reference/gmail/gmail-app)
- [Workspace 앱 액세스 제어](https://support.google.com/a/answer/7281227)
