# B5-1 교안 최신화 및 평가 완료 점검 (CP01~CP10)

## 사전평가 및 근거의 범위

사용자 제공 코디세이 네이토 AI 사전평가(2026-12-16 05:56:45 KST): **88%, 15/17 PASS, E16·E17 FAIL**. 직전 05:41:52는 94%(16/17, E16 FAIL)로 [기록](nato-preassessment-20261216.md)하였다. 두 번째 평가기가 인용한 제10장·제12장에 오래된 설명이 남아 있었다. 새 점수나 공식 PASS는 추정하지 않는다. 공식 원문 및 채점 규칙은 변경하지 않았다.

현행 제품 기준 main [de80a40](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/commit/de80a40e4009f676a3090c12ec9f97df2255ccc5): [PR #5](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/pull/5), [기준 GitHub Actions](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859) Python 3.8/3.12 각각 80/80 PASS. 필수 요구사항 8묶음 및 10개 명령 [추적표](traceability.md). 초판 실습 및 성능 수치는 당시 기록이며 현행 실행 코드·시험과 구분한다.

## 17개 문항별 최신 보완 근거

| 문항 | 사용자 제공 05:56 결과 | 현행 보완 근거 (공식 재평가 전) |
|---|---|---|
| E01 | PASS | [6장 기본 명령 출력·SET/GET LRU·KEYS 범위](../chapters/06-string-engine-and-commands.md) |
| E02 | PASS | [7장 CONFIG 축소·반복 제거](../chapters/07-memory-limit-and-lru.md), [NP 통합 시험](../../tests/integration/test_nato_review.py) |
| E03 | PASS | [7장 INFO 필드 순서·논리 바이트와 RSS](../chapters/07-memory-limit-and-lru.md) |
| E04 | PASS | [8장 정수 올림·경계·만료 삭제](../chapters/08-ttl-and-consistency.md) |
| E05 | PASS | [9장 표준 오류와 따옴표](../chapters/09-cli-and-standard-errors.md), [실제 출력](../evidence/captures/cli-errors.txt) |
| E06 | PASS | [3장 여섯 연산·노드 이동 전후·O(1)](../chapters/03-doubly-linked-list.md) |
| E07 | PASS | [4장 해시 계산·버킷 인덱스 예시](../chapters/04-hash-map.md) |
| E08 | PASS | [4장 체이닝 충돌·기존 노드 재배치](../chapters/04-hash-map.md) |
| E09 | PASS | [4장 0.75 초과·용량 4→8 예시](../chapters/04-hash-map.md) |
| E10 | PASS | [6장 해시맵과 DLL 역할 및 필요성](../chapters/06-string-engine-and-commands.md) |
| E11 | PASS | [7장 평균 조회·최악 충돌·O(1) 이동](../chapters/07-memory-limit-and-lru.md) |
| E12 | PASS | [8장 최소 힙·지연 삭제 비용과 재구성 제안](../chapters/08-ttl-and-consistency.md) |
| E13 | PASS | [7장 상태별 used_memory·evicted_keys 변화표](../chapters/07-memory-limit-and-lru.md) |
| E14 | PASS | [6장 GET 순서](../chapters/06-string-engine-and-commands.md), [8장 만료 직전/직후](../chapters/08-ttl-and-consistency.md) |
| E15 | PASS | [12장 LFU 빈도·동률·감쇠 및 비용](../chapters/12-deliverables-and-technical-explanation.md) |
| E16 | FAIL | **설명 보완**: [10장 실제 10만 건 결과·샤딩·병렬화·I/O](../chapters/10-integration-and-performance.md), [12장 답변](../chapters/12-deliverables-and-technical-explanation.md), [상세 확장 설계](../design/scaling-100k.md) |
| E17 | FAIL | **설명 보완**: [12장 산정 변경의 INFO, LRU/OOM, 예상 출력 및 채점 영향·새 평가 시 기준 변경](../chapters/12-deliverables-and-technical-explanation.md), [공식 답변](answers.md#b5-1-e17) |

평가 항목 #1~#17의 최신 설명을 기존 교안·답변에 연결했다. 제공 결과는 그대로 보존하며 보완 후 공식 17/17 통과 여부는 네이토 재평가 전에는 확인할 수 없다.

## CP 단계별 완료 및 검증

| 단계 | 범위 |
|---|---|
| CP01 | 12장 교안·12실습 초기 상태 및 현재 실행 구분 |
| CP02 | DLL 노드 전후 연결 및 O(1) 근거 |
| CP03 | 해시 계산·충돌·리해싱의 숫자 예시 |
| CP04 | 기본 명령과 해시맵·DLL 역할, GET 순서 |
| CP05 | CONFIG 축소·회계 변화·INFO 출력 |
| CP06 | TTL 경계 정수 올림·지연 삭제·정리 설계 |
| CP07 | 표준 오류·잘못된 따옴표 |
| CP08 | 10만 건 병목·샤딩·병렬화·I/O 설명 및 재현 경로 |
| CP09 | LFU 동률·감쇠·메모리 산정 변경이 채점에 미치는 영향 |
| CP10 | 17문항 대응표·README·운영 전략·진행 기록 최신화, 기존 기능과 문서 구조 보존 및 회귀 검사 |

## CP 후보 작업 공간 검증

Python 3.12.16에서 기존 테스트 80/80 PASS, 1,000건 저장·조회·만료 정리 PASS(정리 후 remaining=0, used_memory=0, evicted_keys=0), 문서 링크 검사 PASS. 12장·12실습의 기존 제목 및 모든 코드 블록을 원본과 대조해 동일함을 확인했다. 공식 원문·제품 코드·기존 80개 시험·CI 변경 없음. GitHub의 후보와 main 실행 결과는 [Actions](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions)에서 확인한다.

## EP01~EP07 마지막 평가 전 문서 일치 점검

[기준 main de20776](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/commit/de207762940273ea2dd8626d033b4ddcbbde737f) 및 [원격 Python 3.8/3.12 각각 80/80 PASS](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49647183952)를 확인했다. CP 이후 남은 위험은 README의 초판 통합 상태와 평가/발표 문서 일부에 분산된 E16·E17 설명이었다.

- EP01 README 초판 기록·현행 제품·학습자 수행 상태를 구분.
- EP02 E16 답변과 제10장/안내/근거에서 샤딩·병렬화·I/O 및 제약을 직접 설명.
- EP03 E17 답변과 제12장/안내/근거에 INFO·LRU/OOM·evicted_keys와 예상 출력/채점 변화 및 공정한 기준 보정 명시.
- EP04 설명·재현·체크리스트·모의 평가·발표 원고·포트폴리오와 추적표 정합성 보완.
- EP05 공식 평가 17문항 및 기존 기능 근거를 전수 대조.
- EP06·EP07 제품 구현·공식 원문·시험·교안 목차/코드 유지, 후보 및 병합 후 회귀 검증은 [Actions](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions)에서 확인.

EP 작업 공간 Python 3.12.16: 기존 80/80 PASS, 1,000건 저장·조회·만료 정리 PASS(키/논리 메모리/자동 제거 수 0), 문서 경로·앵커 검사 PASS. 문항별 답변·평가 안내·기술 설명·근거·재현·전문가 질의응답 여섯 문서의 공식 질문을 원문과 대조해 각각 17/17 일치했다. 같은 여섯 문서에 E16 샤딩/병렬화/I/O 및 E17 INFO/OOM/evicted_keys/채점 설명이 있음을 확인했다. 실제 제품의 한도 6에서 SET a x 성공, INFO 사용량 2/한도 6/제거 0을 재확인했으며 대체 모델의 8바이트 오버헤드는 가정 예시이다.

위 EP 단계에서는 당시 사용자 제공 평가 88%(15/17) 이후 새 네이토 평가를 실행하지 않았다. 이후 사용자가 평가 항목 E15의 FAIL 근거를 전달했다(전체 점수는 제공되지 않음).

## E15 추가 보완 — 사용자 제공 최신 지적

네이토가 인용한 README 제12.3절 목차에는 LFU가 언급되었으나 상세 빈도 추적·자료구조 변경·교체 정책이 README 본문에 직접 설명되지 않았다. 제12장 및 E15 문항별 답변에는 이미 LFU 설계가 있었음을 확인했다. [README 제16절 평가 준비](../../README.md#16-평가-준비)에 빈도 카운터, 빈도별 이중 연결 리스트, min_freq, 성공 접근 시 빈도 갱신, 동률 LRU 처리, 빈도 감쇠, 시간복잡도 및 비용을 직접 추가했다. 공식 제품의 LRU 동작 및 공식 평가 질문은 변경하지 않았다. LFU는 구현이 아닌 확장 설계 제안이다. 최신 네이토 결과 중 E15 FAIL만 전달되었으며 개선 후 공식 재평가 결과는 미확인이다. 이전 점수를 신규 점수로 추정하지 않는다.

## 완료되지 않았거나 별도로 확인할 사항

- **네이토 재평가**: E15 보완 이후 공식 재평가는 미확인이다. 평가 기회가 남아 있을 때만 사용자 재평가가 가능하다. 이전 88%는 해당 시점의 기록이며 최신 전체 점수는 제공되지 않았다.
- **학습자 직접 실습·발표·공식 제출/인수**: 사용자 실제 수행과 평가 결과는 NOT_VERIFIED. [학습자 기록](learner-rehearsal-record.md).
- **선택 기능 및 확장 설계**: LFU·샤딩·병렬화·I/O 최적화는 설명용 확장 제안이며 구현·성능 검증 대상이 아니다. 제11장 선택 기능도 필수 제품에 통합하지 않았다.
- **측정 한계**: 10만 건은 현행 단일 엔진·고정 키 분포 기반 실측이다. 실제 동시 부하·네트워크·변경된 메모리 산정 모델의 성능을 입증하지 않는다.
- **검증 독립성**: 순차 수정·자체 시험 및 GitHub Actions 실행은 별도 공식 평가/독립 Codex Cloud 검증을 대체하지 않는다.
