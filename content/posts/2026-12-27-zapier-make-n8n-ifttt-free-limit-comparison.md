---
title: Zapier Make n8n IFTTT 무료 한도 비교 — 폴링 크레딧 차감·과금 단위 차이
date: "2026-12-27 20:30"
category: 업무자동화
tags: Zapier무료한도, Make무료한도, n8n무료, IFTTT크레딧, 자동화툴비교
excerpt: 무료로 업무 자동화를 붙여 보려고 Zapier·Make·n8n·IFTTT를 나란히 열었다. Zapier 무료는 월 100태스크·2단계 Zap, Make는 월 1,000크레딧·활성 시나리오 2개, IFTTT는 10월 28일 개편 뒤 월 1,000크레딧·애플릿 무제한, n8n은 무료 클라우드가 없고 셀프호스팅만 무료다. 과금 단위와 폴링 차감 차이를 공식 문서 기준으로 정리했다.
image: assets/images/zapier-make-n8n-ifttt-free-hero.webp
image_alt: 책상에 앉아 네 개의 둥근 패널을 바라보는 사람의 뒷모습 — 패널마다 태스크 카드, 동전 더미, 구름과 서버, 번개와 자물쇠가 놓여 있고 점선과 톱니바퀴로 이어진 모습을 그린 플랫 라인 일러스트
---

어제 저녁에 반복 업무 하나를 무료 자동화로 붙이려고 Zapier, Make, n8n, IFTTT를 차례로 열었다. 결론부터 적으면 **Zapier 무료는 월 100태스크·2단계 Zap**, **Make 무료는 월 1,000크레딧·활성 시나리오 2개**, **IFTTT 무료는 월 1,000크레딧·애플릿 무제한**, **n8n은 무료 클라우드 없이 셀프호스팅만 무료**다. 숫자보다 '무엇을 1건으로 세는지'(과금 단위)가 달라 실제 쓸 수 있는 양은 크게 벌어진다. 수치는 12월 27일 공식 자료 기준이다.

## 네 툴 무료 한도 한눈에 비교

| 툴 | 무료 한도 | 과금 단위 | 폴링 간격 | 무료 제약 |
| --- | --- | --- | --- | --- |
| Zapier | 월 100태스크 | 태스크(성공한 액션 1회) | 15분 | Classic Zap은 트리거 1+액션 1(2단계), 사용자 1명 |
| Make | 월 1,000크레딧 | 크레딧(모듈 실행 1회) | 15분 | 활성 시나리오 2개, 실행당 최대 5분 |
| n8n | 무료 클라우드 없음(14일 체험 1,000실행) | 실행(워크플로 전체 1회) | 셀프호스팅은 직접 설정 | Cloud Starter는 월 20유로(연 결제)부터 |
| IFTTT | 월 1,000크레딧 | 크레딧(트리거·액션·필터·쿼리 각각) | 1시간 | 기능·서비스·애플릿 전부 개방 |

## 과금 단위가 다르다 — 태스크·크레딧·실행

Zapier의 태스크는 **성공한 액션 1회**다. 트리거는 세지 않고, 필터나 경로 분기, 오류로 멈춘 액션도 차감하지 않는다. 무료 100태스크는 액션 성공 100번이다.

Make는 모듈이 실행될 때마다 크레딧이 든다. 검색은 여러 건이어도 1크레딧, 액션은 항목(번들) 하나마다 1크레딧이다. 라우터·필터·에러 핸들러는 0크레딧이다. 시트에 10행을 한 번에 쓰면 10크레딧이 빠진다.

![행 하나로 세는 카드, 모듈마다 점이 붙은 세 칸 파이프라인, 통째로 한 번에 감싼 긴 통로, 알림·필터·화살표에 각각 점이 붙은 모습을 그린 과금 단위 비교 일러스트](/assets/images/zapier-make-n8n-ifttt-credit-units.webp)

n8n은 실행(Execution) 단위다. 워크플로가 한 번 돌면 단계가 하나든 스무 개든 1실행이다. 단계 수를 신경 쓰지 않아도 되지만 서버가 돌아가야 한다.

IFTTT는 10월 28일 개편 이후 크레딧제다. 트리거 발동, 액션 성공, 쿼리·필터 실행에 각각 크레딧이 들고, 필터가 모든 액션을 건너뛰거나 액션이 실패하면 차감하지 않는다.

## 폴링은 언제 차감되나 — 여기가 함정

Zapier는 폴링을 아무리 자주 해도 태스크를 쓰지 않는다. 2분마다 확인해 한 달에 2만 번 넘게 찍어도 과금하지 않는다고 도움말에 적혀 있다. 무료 폴링 간격은 15분 고정이다.

IFTTT도 트리거로 이어지지 않은 폴링 확인은 0크레딧이다. 무료는 1시간마다 하루 24번 확인하지만 크레딧이 빠지지 않는다.

![큰 시계를 가운데 두고 주위에 크기가 다른 시계 넷과 점선 화살표가 이어지고, 왼쪽에 비워지는 동전 단지와 일시정지 기호, 오른쪽에 구름과 서버가 놓인 폴링 주기 일러스트](/assets/images/zapier-make-n8n-ifttt-polling-interval.webp)

Make만 다르다. 도움말 '기능별 크레딧 사용'(12월 16일 갱신)은 트리거가 새 데이터를 반환할 때만 1크레딧을 쓰고, 없으면 0크레딧이라고 적는다. 그런데 Make Academy 강의에는 첫 모듈이 항상 1크레딧이라고 남아 있다.

> **꼭 확인** Make 무료는 15분 간격이라 하루 96번 예약 실행된다. 빈 확인에도 1크레딧이 빠지는 계정이라면 폴링만으로 월 2,880크레딧이 나가 1,000크레딧을 열흘 만에 바닥낸다. 내 시나리오 History에서 빈 실행(check run)의 크레딧을 먼저 확인할 것. 남은 크레딧은 Make와 IFTTT 모두 이월되지 않는다.

## n8n만 무료 클라우드가 없다

n8n Cloud에는 평생 무료 요금제가 없다. 14일 체험(Pro 기능, 1,000실행, Starter 성능)만 있고, 끝나면 인스턴스가 삭제된다. 워크플로는 90일 안에 내려받으면 된다.

계속 무료로 쓰려면 직접 설치하는 Community Edition이다. 기능은 거의 다 있지만 서버·업데이트·백업은 내 몫이다. Cloud는 Starter 월 20유로(연 결제)에 월 2,500실행, Pro가 월 50유로부터다.

> **꼭 확인** n8n Community Edition은 오픈소스가 아니라 Sustainable Use License다. 개인·비상업 용도나 사내 업무용은 무료지만, 고객이 직접 워크플로를 만들게 서비스로 제공하거나 화이트라벨로 파는 건 안 된다. 고객 대신 만들어 주고 유지보수·교육비를 받는 건 된다.

## 고르기 전 체크리스트

| 내 상황 | 먼저 볼 기준 |
| --- | --- |
| 하루 몇 건 안 되는 개인 자동화 | Zapier 무료(100태스크, 트리거 1+액션 1) 또는 IFTTT 무료(애플릿 무제한, 1시간 폴링) |
| 조건 분기·여러 단계가 필요 | Make 무료(활성 2개, 15분 간격). 빈 폴링 차감 여부부터 확인 |
| 단계가 많고 데이터를 밖으로 못 내보냄 | n8n Community Edition 셀프호스팅(서버·백업은 직접) |
| 스마트홈·SNS 단순 연결 | IFTTT(폴링 1시간은 감안) |

무료 한도만 보면 IFTTT가 후해 보이지만 1시간 폴링이라 급한 알림에는 못 쓴다. 나는 개인 자동화는 Zapier나 IFTTT, 여러 단계면 Make, 손이 가도 데이터를 내 안에 두고 싶으면 n8n 순으로 본다.

## 자주 묻는 질문

**Q. Zapier 무료 100태스크로 자동화를 몇 개 돌릴 수 있나?**
하루 3번, 액션 1개짜리면 한 달 약 90태스크다. 2단계 Zap 하나로 거의 꽉 찬다. 액션이 여러 개인 Classic Zap은 유료라 무료에서는 트리거 1개·액션 1개까지만 만든다.

**Q. IFTTT 무료 크레딧은 어디서 보고, 언제 멈추나?**
ifttt.com/billing에서 남은 크레딧과 사용량을 본다. 트리거·액션이 각 1크레딧이면 2단계 앱릿을 하루 17번 넘게 돌릴 때 월 1,000개가 모자란다. 크레딧이 바닥나면 애플릿이 멈추고, 그동안 일어난 이벤트는 나중에 되살아나지 않는다.

**Q. n8n 무료 체험이 끝나면 어떻게 되나?**
업그레이드하지 않으면 체험이 만료되고 인스턴스가 삭제된다. 워크플로는 종료 후 90일 안에 내려받을 수 있다. 계속 무료로 쓰려면 Community Edition을 직접 설치해야 한다.

반복 업무를 옮기는 순서는 [반복 업무 자동화 순서](/posts/repeat-work-automation-order/), 맡김 범위는 [AI 도구 역할 나누기](/posts/ai-tool-role-split/)에 정리해 두었다.

출처
- [Zapier 요금제](https://zapier.com/pricing)
- [Zapier — What's included in Zapier's Free plan?](https://help.zapier.com/hc/en-us/articles/32337438839565-What-s-included-in-Zapier-s-Free-plan)
- [Zapier — How is task usage measured in Zapier?](https://help.zapier.com/hc/en-us/articles/8496196837261-How-is-task-usage-measured-in-Zapier)
- [Zapier — How Classic Zap triggers work](https://help.zapier.com/hc/en-us/articles/8496244568589-How-Classic-Zap-triggers-work)
- [Make 요금제](https://www.make.com/pricing)
- [Make — How features use credits](https://help.make.com/how-features-use-credits)
- [Make Academy — Introduction to Operations and Credits](https://academy-content.make.com/courses/make-foundation-operations-credits/01-introduction-to-operations-and-credits/)
- [Make — Extra credits](https://help.make.com/extra-credits)
- [n8n 요금제](https://n8n.io/pricing/)
- [n8n Docs — Try free then choose a plan](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial)
- [n8n Docs — Community license](https://docs.n8n.io/n8n-community-license)
- [n8n Docs — License FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq)
- [IFTTT 요금제](https://ifttt.com/plans)
- [IFTTT — Put AI to work for you (2026-10-28)](https://ifttt.ai/explore/put-ai-to-work-for-you)
