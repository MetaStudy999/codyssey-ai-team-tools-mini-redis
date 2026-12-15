# 미션 B5-1 · Mini Redis

**최신 상태:** [2026-12-16 05:56:45 네이토 결과 및 교안 최신화](docs/evaluation/curriculum-readiness.md). 이전 사전평가 및 시험 결과는 해당 시점 기록이다.

정보를 엄청 빠르게 찾아주는 작은 저장소 만들기 — 해시맵·이중 연결 리스트·최소 힙을 직접 구현해 메모리 기반 키-값 저장소의 원리를 학습한다.

> 필수 명령 10종을 실행할 수 있다. 시험 결과와 학습자 검증 상태는 [진행 기록](docs/progress.md#mission-dev-20261212-01)에 있다.

**대상별 바로가기:** [통합 설계](docs/design/README.md) · [코드 읽기](docs/design/code-reading-guide.md) · [최종 보완 검증](docs/evidence/final-review.md) · [AI 평가·전문가](docs/evaluation/EVALUATION_GUIDE.md) · [입문자](#13-장별-따라하기) · [개발자](#12-빠른-시작) · [발표·포트폴리오](#19-발표-및-포트폴리오) · [AI 운영 지침](AGENTS.md)

## 01. 프로젝트 소개
정보를 엄청 빠르게 찾아주는 작은 저장소 만들기 — 해시맵·이중 연결 리스트·최소 힙을 직접 구현해 메모리 기반 키-값 저장소의 원리를 학습한다.

## 02. 프로젝트 기본 정보
| 항목 | 내용 |
|---|---|
| 미션 | B5-1 |
| 분야 | AI/SW 기초 · 자료구조와 알고리즘 |
| 학습시간 | 80시간 (공식 기준, 실제 투입 시간 아님) |
| 학습 목차 | 12장 (신규) |
| 필수/선택 | 필수 |
| 저장소 | https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis |

[공식 미션](docs/mission.md) · [공통 양식](README_TEMPLATE.md) · [맞춤형 운영 전략](docs/mission-profile.md)

## 03. 문제 정의
빠른 조회뿐 아니라 메모리 한도와 데이터 유효 기간을 관리하는 저장 엔진이 필요하다. 내장 컬렉션에 의존하지 않고 내부 자료구조와 알고리즘을 이해하는 것이 목표다.

## 04. 학습 목표
체이닝 충돌 해결, 부하율과 확장, O(1) 리스트 연산과 평균적 LRU 조회, 최소 힙 기반 TTL, UTF-8 메모리 산정 및 제거 흐름을 설명한다.

## 05. 구현 현황
저장소 루트의 `main.py`로 Mini Redis를 실행한다. 10장 통합 실습의 구현을 사용하며, 큰 만료 시간에서도 오차가 생기지 않도록 정수 단위로 시간을 계산한다.

[10단계 진행 현황](docs/progress.md)

## 06. 핵심 기능
필수: 해시맵/이중 연결 리스트/최소 힙 직접 구현, SET·GET·DEL·EXISTS·DBSIZE·KEYS·CONFIG SET maxmemory·INFO memory·EXPIRE·TTL, CLI 오류 처리. 선택: 동적 배열, 스택/큐/덱 문서, 이진 트리, BST, Pub/Sub.

## 07. 기술 스택
Python 3.8 이상. 내장 dict/set/collections 금지, 고정 길이 배열·인덱스 접근 수준 저장소는 원문 허용 범위 내 선택. 네트워크·영속성·복잡 자료형·동시성은 필수 범위 아님.

## 08. 시스템 아키텍처
CLI/REPL → 공통 명령 파서(1회) → TTL·메모리·기본 엔진 → 해시맵(키 조회), 이중 연결 리스트(LRU), 최소 힙(TTL) → Redis 스타일 출력. [아키텍처 및 의존 관계](docs/design/architecture.md) · [명령 흐름](docs/design/command-flow.md).

## 09. 내부 동작 원리
명령 전 만료 확인 → 키 연산 → 성공한 SET/GET에 LRU 갱신 → UTF-8 키/값 바이트 합산 → 한도 초과 시 LRU 제거 또는 단일 엔트리 OOM. SET 덮어쓰기는 TTL 초기화, DEL은 관련 구조 제거.

## 10. 프로젝트 구조
```text
main.py                   실행 진입점 (기존 명령 유지)
src/
  cli.py                  사용자 명령 입력 및 출력
  core/                   Engine → MemoryEngine → TTLEngine
  structures/             해시맵, 이중 연결 리스트, 최소 힙
tests/
  unit/                   개별 자료구조·엔진 검증
  integration/            명령 및 정합성 검증
  runtime/                실제 CLI 검증
benchmarks/               입력 크기별 성능 측정
docs/
  design/                 통합 설계 및 코드·알고리즘 안내
  chapters/               기존 12장 교안
  labs/                   기존 12장 독립 실습
  evaluation/             공식 17문항 추적 및 재현
  presentation/           기존 발표 슬라이드 원고·대본·데모
  evidence/               신규 검증 결과
assets/diagrams/          실제 구현 관계도
archive/legacy/           기존 백업 원본
scripts/                  문서 경로 검증
.github/workflows/        자동 시험
```

[통합 설계](docs/design/README.md) · [실제 소스](src/) · [시험](tests/) · [성능 측정](benchmarks/) · [기존 보관 교안](archive/legacy/docs/).

루트의 고전적인 모듈 파일명은 기존 실습과 가져오기(import) 호환용이며, 실제 구현은 src/에 한 번만 정의한다. 제3~11장 독립 실습은 실습 문서의 임시 작업 폴더에서 재현하고 제품 코드를 덮어쓰지 않는다.

## 11. 개발환경
Python 3.8 이상. 실제 Python 버전 및 개발 경로를 실습 전에 확인한다. 내장 자료형 제한을 코드 검토와 시험으로 확인한다.

## 12. 빠른 시작
저장소 루트에서 표준 라이브러리가 포함된 Python 3.8 이상으로 실행한다.

```bash
python3 --version
python3 -B main.py
```

프롬프트에서 `SET greeting "안녕하세요"`, `GET greeting`, `INFO memory`를 차례로 입력한다. `exit` 또는 `quit`을 입력하면 종료한다.

## 13. 장별 따라하기

공식 미션 및 평가항목에 연결된 12장 학습 목차이다. 통합 제품의 [기준 GitHub Actions](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49647183952)는 Python 3.8/3.12 각각 80/80 PASS, 필수 요구사항 8묶음·10개 명령을 검증했다. 아래 독립 예제 수치는 초판 학습 기록이며 학습자 직접 실습 및 공식 평가 인수와는 구분한다. 과거 자료는 [원본 백업](archive/legacy/)에서 참고한다. 공식 평가 질문은 평가 원문에 있다.

### 제1장. 미션 이해와 메모리 저장소의 원리

[제1장 따라하기 교안](docs/chapters/01-mission-and-memory-store.md) · [제1장 실습](docs/labs/01-mission-and-memory-store.md) — 문서 작성 완료, 학습자 직접 실습 미확인.

- 1.1 Redis의 활용과 Mini Redis의 필수 구현 범위
- 1.2 키-값 저장소와 해시맵·리스트·힙의 역할
- 1.3 LRU·TTL·메모리 한도의 전체 처리 흐름

### 제2장. 개발환경과 저장 엔진 설계

[제2장 따라하기 교안](docs/chapters/02-environment-and-engine-design.md) · [제2장 실습](docs/labs/02-environment-and-engine-design.md) — 문서 작성 완료, 학습자 직접 실습 미확인.

- 2.1 Python 3.8 이상 및 실행 환경 확인
- 2.2 모듈 분리와 엔진·CLI 인터페이스
- 2.3 내장 dict/set/collections 금지 및 허용 저장소 범위
- 2.4 시간복잡도·테스트·문서화 기초

### 제3장. 이중 연결 리스트 직접 구현

[제3장 따라하기 교안](docs/chapters/03-doubly-linked-list.md) · [제3장 실습](docs/labs/03-doubly-linked-list.md) — 초판 독립 예제 10/10 PASS; 현행 통합 제품 기준 CI 통과. 학습자 직접 재현 미확인.

- 3.1 prev/next/data 노드와 머리·꼬리 연결
- 3.2 insert_front/insert_back 구현
- 3.3 remove_front/remove_back/remove_node 구현
- 3.4 move_to_front와 O(1) 연산 검증

### 제4장. 해시맵 직접 구현

[제4장 따라하기 교안](docs/chapters/04-hash-map.md) · [제4장 실습](docs/labs/04-hash-map.md) — 초판 독립 시험 8/8 PASS; 현행 통합 제품 기준 CI 통과. 학습자 직접 재현 미확인.

- 4.1 해시 함수와 버킷 인덱스 설계
- 4.2 체이닝 충돌 해결
- 4.3 put/get/remove/contains/keys/size 구현
- 4.4 로드 팩터 0.75 초과 시 2배 확장·재해싱
- 4.5 평균/최악 복잡도와 충돌·경계 시험

### 제5장. 최소 힙 직접 구현

[제5장 따라하기 교안](docs/chapters/05-min-heap.md) · [제5장 실습](docs/labs/05-min-heap.md) — 초판 독립 시험 8/8 PASS; 현행 통합 제품 기준 CI 통과. 학습자 직접 재현 미확인.

- 5.1 완전 이진 트리와 배열 인덱스
- 5.2 push/pop/peek/size 구현
- 5.3 _heapify_up/_heapify_down 구현
- 5.4 (expire_at, key) 순서 및 동률·빈 힙 검증

### 제6장. String 저장 엔진과 기본 명령어

[제6장 따라하기 교안](docs/chapters/06-string-engine-and-commands.md) · [제6장 실습](docs/labs/06-string-engine-and-commands.md) — 초판 독립 시험 8/8 PASS; 현행 통합 제품 기준 CI 통과.

- 6.1 키-값 엔트리와 세 자료구조 연결
- 6.2 SET/GET·성공 시 LRU 추적 연결
- 6.3 DEL/EXISTS·관련 상태 제거
- 6.4 DBSIZE/KEYS와 Redis 스타일 출력

### 제7장. 메모리 제한과 LRU 자동 제거

[제7장 따라하기 교안](docs/chapters/07-memory-limit-and-lru.md) · [제7장 실습](docs/labs/07-memory-limit-and-lru.md) — 초판 독립 시험 10/10 PASS; 현행 통합 제품 기준 CI 통과.

- 7.1 UTF-8 키/값 바이트 합산 및 오버헤드 제외
- 7.2 CONFIG SET maxmemory·0 무제한
- 7.3 해시맵과 리스트 노드 참조를 결합한 사용 순서 관리
- 7.4 초과 시 LRU 제거·evicted_keys 누적·단일 엔트리 OOM
- 7.5 INFO memory 및 메모리 경계 검증

### 제8장. 최소 힙 기반 TTL과 일관성 관리

[제8장 따라하기 교안](docs/chapters/08-ttl-and-consistency.md) · [제8장 실습](docs/labs/08-ttl-and-consistency.md) — 초판 독립 시험 11/11 PASS; 현행 통합 제품 기준 CI 통과.

- 8.1 EXPIRE/TTL의 정상·즉시 만료·-1/-2 규칙
- 8.2 명령 전 만료 확인과 가장 이른 만료 탐색
- 8.3 SET 덮어쓰기 TTL 초기화·DEL 연계
- 8.4 만료된 GET의 LRU 미갱신 및 지연 삭제 전략

### 제9장. CLI와 표준 오류 처리

[제9장 따라하기 교안](docs/chapters/09-cli-and-standard-errors.md) · [제9장 실습](docs/labs/09-cli-and-standard-errors.md) — 초판 독립 REPL 시험 10/10 PASS; 현행 통합 CLI 기준 CI 통과, 학습자 인수 미확인.

- 9.1 REPL 및 mini-redis> 프롬프트
- 9.2 명령 파싱·값/따옴표 입력
- 9.3 잘못된 명령·인자·정수·OOM 오류
- 9.4 exit/quit 및 반복 실행 안정성

### 제10장. 통합 실습과 기능·성능 검증

[제10장 따라하기 교안](docs/chapters/10-integration-and-performance.md) · [제10장 실습](docs/labs/10-integration-and-performance.md) — 초판 통합 시험 6/6 PASS; 현행 제품 80/80 PASS 및 10만 건 반복 실측. 학습자 인수 미확인.

- 10.1 필수 명령 10종 및 정상/실패/경계 사례
- 10.2 LRU·TTL·UTF-8 메모리 상호작용 검증
- 10.3 소스의 자료형 제한·모듈·docstring 확인
- 10.4 실제 입력 크기별 조회·메모리 측정 및 한계

### 제11장. 선택 과제: 자료구조와 메시징 확장

[제11장 따라하기 교안](docs/chapters/11-optional-data-structures-and-messaging.md) · [제11장 실습](docs/labs/11-optional-data-structures-and-messaging.md) — 초판 선택 독립 시험 4/4 PASS; 선택 기능은 필수 제품 범위 밖이며 통합하지 않음.

- 11.1 동적 배열 및 2배 capacity 확장
- 11.2 스택/큐/덱 조사 및 STACK_QUEUE_DEQUE.md
- 11.3 이진 트리 전위·중위·후위·레벨 순회
- 11.4 BST 삽입·탐색·삭제·중위 순회
- 11.5 Pub/Sub 발행·구독 및 큐 활용

### 제12장. 결과물 정리와 기술 설명

[제12장 따라하기 교안](docs/chapters/12-deliverables-and-technical-explanation.md) · [제12장 실습](docs/labs/12-deliverables-and-technical-explanation.md) — 초판 회귀 시험 37/37 PASS(과거 기록); 현행 기준 CI 80/80 PASS 및 10만 건 반복 실측. 교안 12장·실습 12개 완료, 학습자·공식 평가 인수 미확인.

- 12.1 CLI 프로그램과 실행·사용 방법 정리
- 12.2 자료구조 선택 근거·시간복잡도·검증 결과
- 12.3 LFU·10만 건 확장·메모리 오버헤드 모델 비교
- 12.4 실제 구현과 확장 제안의 한계 구분

## 14. 실행 화면 및 시연
`CONFIG SET maxmemory 30` 후 `SET user:1 Alice`, `SET user:2 Bob`, `SET user:3 Charlie`를 입력한다. `GET user:1`은 `(nil)`을 출력하고 `INFO memory`는 사용량 `22`, 한도 `30`, 자동 제거 수 `1`을 출력한다.

## 15. 기능 시험 및 검증
저장소 루트에서 자료구조 단위 시험, 엔진 회귀 시험, CLI 프로세스 시험을 실행한다.

```bash
python3 -B -m unittest discover -s tests -v
```

[요구사항·시험 추적표](docs/evaluation/traceability.md) · [신규 구조 검증 증거](docs/evidence/verification.md) · [과거 실행 기록](docs/progress.md#시험-명령과-결과). 성능은 Linux에서 `python3 -B -m benchmarks.measure_engine 1000`으로 재현한다.

## 16. 평가 준비
[공식 평가 원문](docs/evaluation/criteria.md) · [요구사항 및 평가 추적표](docs/evaluation/traceability.md) · [미션 요구사항](docs/mission.md)

공식 체크리스트 17문항을 원문 순서대로 매핑했다. 기능 동작 5문항은 실제 시험 결과가 있으며, 설명형 12문항은 기술 근거를 연결했고 학습자 직접 설명은 미확인이다.

[네이토 사전평가 보완](docs/evaluation/nato-preassessment-20261216.md) · [10만 건 확장 설계](docs/design/scaling-100k.md) · [최종 평가 준비](docs/evaluation/final-review.md) · [실전 평가 안내](docs/evaluation/EVALUATION_GUIDE.md) · [문항별 답변](docs/evaluation/answers.md) · [근거 목록](docs/evaluation/evidence.md) · [재현 계획](docs/evaluation/reproduction.md) · [모의 평가](docs/evaluation/rehearsal.md). 공식 채점 방식 및 최신 점수는 확인되지 않았다.

**확장 평가의 핵심 답변:**

- E15 — **LFU(Least Frequently Used, 사용 빈도가 가장 낮은 키 우선 제거)로 전환할 때의 자료구조·추적 방식·교체 정책:** 기존 LRU(Least Recently Used, 가장 오래 사용하지 않은 키 우선 제거)는 최근 사용 시점으로 판단하지만 LFU는 접근 횟수로 판단한다. 해시맵 엔트리에 빈도 카운터(frequency)와 노드 참조를 추가하고, 단일 LRU 이중 연결 리스트를 **빈도별 이중 연결 리스트**로 바꾼다. 빈도별 목록을 찾는 해시맵과 최저 빈도(min_freq)를 추적할 구조를 둔다.
  - **빈도 추적:** 신규 SET은 빈도 1로 등록한다. 성공한 GET 또는 기존 키의 성공한 SET은 현재 빈도 f를 f+1로 증가시키고 기존 빈도 목록에서 노드를 빼서 다음 빈도 목록의 머리로 옮긴다(이 정책은 설계 예시). 조회 실패·만료·EXISTS·TTL은 접근 빈도를 증가시키지 않는다. DEL·만료·자동 제거 시 해당 노드도 빈도 목록에서 삭제한다.
  - **교체 기준:** 메모리 한도를 초과하면 현재 최소 빈도(min_freq)에 속한 키를 우선 제거한다. 같은 빈도에서는 해당 목록의 가장 오래 사용하지 않은 키(꼬리)를 제거한다. 제거 후 빈 목록은 정리하고 다음 최소 빈도를 갱신한다. 비어 있지 않은 빈도 목록의 순서도 연결해 두면 최소 빈도 변경을 빠르게 처리할 수 있다.
  - **계산 예시:** A의 접근 빈도 5, B의 빈도 3, C의 빈도 1인 경우 LFU는 C를 먼저 제거한다. C와 D가 각각 빈도 1이라면 더 오래 사용하지 않은 키를 제거한다. 특정 키의 과거 높은 빈도로 인한 고착을 줄이려면 주기적 빈도 감쇠(예: 횟수 절반 감소)나 최근 구간의 사용 빈도를 검토하며, 빈도별 목록 재구성·최소 빈도 재계산 비용이 발생한다.
  - **복잡도와 한계:** 해시 조회와 노드 직접 참조, 빈도 목록 및 최소 빈도를 적절히 관리하면 정상 접근·단일 제거의 평균 O(1)을 목표로 할 수 있다. 감쇠 또는 일괄 재분류는 추가 비용과 메모리를 요구한다. 현행 제품은 공식 필수 LRU 정책 그대로이며 LFU는 평가 E15의 확장 설계 제안으로 실제 구현하지 않았다. [E15 상세 답변](docs/evaluation/answers.md#b5-1-e15) · [제12장 교안](docs/chapters/12-deliverables-and-technical-explanation.md).

- E16 — 10만 건에서는 해시 충돌·재해싱·TTL 집중·메모리·단일 프로세스·입출력(I/O)이 병목 후보이다. 점진적 재해싱과 만료 분산, 데이터 분할(샤딩), 독립 프로세스 병렬화, 일괄 처리·버퍼링·대기열 제한을 검토한다. 키별 순서·전역 한도·통신 비용을 고려하며 엔진 시간과 실제 I/O 왕복 시간을 분리 측정한다. 확장 방안은 미구현 제안이다. [자세한 제10장](docs/chapters/10-integration-and-performance.md).
- E17 — 오버헤드를 used_memory에 포함하면 INFO 사용량이 커지고 같은 maxmemory에서 LRU 제거가 앞당겨지거나 OOM이 발생한다. evicted_keys·DBSIZE·GET 예상 결과도 바뀌어 기존 공식 채점 테스트가 실패할 수 있다. 현재 공식 UTF-8 바이트 산식과 테스트는 유지하고 RSS는 별도 측정한다. 모델을 공식 채점에 변경할 경우 입력·환경·기준선·포함 항목과 단위를 통일하고 한도, INFO 예상 수치, 제거/OOM 경계 시험 및 채점 기준을 함께 보정한다. [자세한 제12장](docs/chapters/12-deliverables-and-technical-explanation.md).

## 17. 트러블슈팅
매우 큰 `EXPIRE` 입력에서 TTL이 증가하던 현상을 재현했다. 현재 실행본은 만료 시각과 남은 시간을 정수 나노초로 계산하며 회귀 시험으로 확인한다.

## 18. 한계 및 확장 방향
실제 Redis 전체를 복제하지 않는다. 해시맵 평균 복잡도와 최악 충돌을 구분하고 LFU·오버헤드·대규모 성능은 평가 질문 및 확장 제안으로 설명한다.

## 19. 발표 및 포트폴리오

[발표 슬라이드](docs/presentation/slides.md) · [발표 대본](docs/presentation/script.md) · [CLI 시연 절차](docs/presentation/demo.md) · [포트폴리오](docs/presentation/portfolio.md)

학습자 직접 발표와 리허설은 확인 대기 상태다. [모의 평가 질문](docs/evaluation/rehearsal.md) · [직접 수행 체크리스트](docs/evaluation/checklist.md)

## 20. 개발 이력 및 참고 자료
작업별 커밋과 검증 기록은 [진행 기록](docs/progress.md#mission-dev-20261212-01)에서 확인할 수 있다.

[Git 이력](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/commits/main/) · [원본 백업](archive/legacy/) · [이전 목차 원본(참고)](archive/legacy/README.md) · [공통 운영 지침](AGENTS.md). [기술 선택 기록](docs/design/decisions.md). 라이선스 및 사용자 직접 수행 기록은 별도 확인이 필요하다.
