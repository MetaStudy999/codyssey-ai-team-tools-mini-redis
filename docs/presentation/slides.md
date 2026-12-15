# B5-1 Mini Redis 발표 슬라이드

[발표 대본](script.md) · [시연 명령](demo.md) · [포트폴리오](portfolio.md)

## 01. 미션 목표

**키를 빠르게 찾고, 한도와 만료를 직접 관리하는 메모리 저장소**

- Python으로 대화형 명령줄 인터페이스(CLI)와 필수 명령 10종을 구현했다.
- 키 조회, 최근 사용 순서, 만료 기한의 처리 흐름을 코드로 설명한다.

[공식 미션](../mission.md)

## 02. 기술 선택

| 구현 | 맡은 일 |
|---|---|
| 해시맵 | UTF-8 기반 해시, 충돌 체인, 부하율 0.75 초과 시 버킷 두 배 확장 |
| 이중 연결 리스트 | 머리에 최근 사용 키, 꼬리에 다음 자동 제거 후보 |
| 최소 힙 | 루트에서 가장 이른 만료 기한 확인 |

키 길이가 고정되고 충돌이 고르게 분포할 때 해시맵 조회는 평균 O(1)이다. 참조가 있는 리스트 노드 이동은 O(1)이다.

[해시맵](../../src/structures/hash_map.py) · [연결 리스트](../../src/structures/linked_list.py) · [힙](../../src/structures/min_heap.py)

## 03. 아키텍처

```mermaid
flowchart LR
    I["터미널 입력"] --> C["main.py · REPL"]
    C --> E["TTL · 메모리 · 문자열 엔진"]
    E --> H["해시맵 · 키 조회"]
    H --> N["엔트리의 LRU 노드 참조"]
    N --> L["이중 연결 리스트 · 사용 순서"]
    E --> M["최소 힙 · 만료 기한"]
    E --> O["Redis 스타일 응답"]
    O --> C
```

유효한 명령은 먼저 만료를 정리한다. 키가 만료되면 같은 삭제 경로에서 사용량과 리스트도 갱신한다.

[CLI](../../main.py) · [문자열 엔진](../../src/core/engine.py) · [메모리 엔진](../../src/core/memory_engine.py) · [TTL 엔진](../../src/core/ttl_engine.py)

## 04. 핵심 기능

- 문자열 명령 · `SET`, `GET`, `DEL`, `EXISTS`, `DBSIZE`, `KEYS`
- 메모리 · `CONFIG SET maxmemory`, `INFO memory`. 키·값의 UTF-8 바이트를 합산하고, 한도를 넘으면 최근에 가장 오래 사용하지 않은 키(LRU)를 제거한다.
- 만료 · `EXPIRE`, `TTL`. 덮어쓰면 유효 기간(TTL)이 초기화된다.
- 단일 엔트리가 한도를 초과하면 저장 전에 메모리 부족(OOM) 오류를 반환한다.

[필수 기능 추적표](../evaluation/traceability.md)

## 05. 실행 시연

**10바이트 한도에서 조회 한 번이 제거 대상을 바꾼다.**

1. `a="한 글"`과 `b=x`로 10바이트를 채운다. `b`에 만료를 예약하고 `GET a`를 한다.
2. `SET c y` 후 `TTL b`는 -2, `INFO memory`는 10바이트·한도 10·제거 1이다.
3. `DEL a` 후 `KEYS`에 `c`가 남는다. `c`에 만료를 설정하고 덮어쓰면 TTL은 -1이다.

[입력 순서와 확인할 값](demo.md#필수-명령-10종-시연) · [실제 터미널 원본 기록](../evidence/captures/cli-functional.txt) · [기록 화면](../../assets/screenshots/cli-functional.png)

## 06. 시험·평가 근거

| 최신 검증 | 결과 |
|---|---|
| 현행 기준 GitHub Actions · Python 3.8 및 3.12 | 각각 80/80 PASS · [병합 후 기준 시험](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49647183952) |
| 공식 필수 요구사항 · 기능형 평가 | 8/8 PASS · 5/5 PASS |
| 10만 건 반복 측정(3회 평균) | SET 1.085초 · GET 0.703초 · TTL 정리 0.697초 |
| 제품 소스 실행 줄 비율(자체 측정) | 390/391, 99.74%; 분기·subprocess 제외 |

평가 ID 17개에 기술 근거가 연결돼 있다. 설명형 12개의 학습자 답변과 공식 인수는 미확인이다.

[최신 시험·반복 측정·커버리지](../evidence/evaluation-readiness.md) · [이전 시험 이력](../progress.md#단계-07-시험과-측정) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 07. 문제 해결

**허용된 최대 TTL에서 1초가 더해지던 오차**

- 원인은 만료 초를 부동소수점 시계 값과 합칠 때의 정밀도 손실이었다.
- 만료 시각을 정수 나노초로 비교하고 남은 초를 정수끼리 계산하도록 수정했다.
- 기존 시험에서 최댓값과 1초 경과 뒤 값이 정확히 일치했다.

[원본 실패와 수정본 시험 기록](../progress.md#시험-명령과-결과) · [경계 시험 코드](../../tests/runtime/test_runtime.py)

## 08. 한계

- 단일 프로세스 메모리 CLI다. 네트워크·영속성·복잡 자료형과 선택 과제는 제품 범위 밖이다.
- 충돌·재해싱·동시 만료·메모리·단일 프로세스·입출력(I/O)이 병목 후보다. 샤딩·독립 프로세스 병렬화·제한된 큐/배치/버퍼링으로 확장하는 방안을 검토한다(미구현 제안). [E16](../evaluation/answers.md#b5-1-e16)
- 오버헤드 포함 산식은 INFO·LRU/ OOM·evicted_keys 기대값을 바꾸어 기존 채점 시험이 실패할 수 있다. 공식 논리 바이트는 유지하고 새 모델은 한도·시험·채점 기준을 함께 보정한다. [E17](../evaluation/answers.md#b5-1-e17)
- 0.697초는 가상 시계로 같은 기한을 맞춘 10만 건의 세 차례 정리 평균이다. 반복 EXPIRE 10,000회에서 힙 기록이 잠시 누적되고 제거 뒤에도 배열 슬롯이 유지됨을 확인했다. 최대 RSS는 프로세스 메모리 지표다.

[미션 제약](../mission.md#7-제약-사항) · [측정 조건](../progress.md#10만-건-충돌-분포와-만료-처리)

## 09. 실행 방법

저장소 루트에서 실행한다. Python 3.8 이상과 표준 라이브러리를 사용한다.

```bash
python3 --version
python3 -B -X utf8 main.py
```

`mini-redis>`가 표시되면 [시연 순서](demo.md#필수-명령-10종-시연)의 명령을 한 줄씩 입력하고 `quit`으로 종료한다.

## 10. 질의응답

- 해시맵과 이중 연결 리스트에서 어떤 참조를 따라 조회와 LRU 갱신을 하나?
- TTL이 만료된 키를 정리해도 `evicted_keys`가 증가하지 않는 이유는 무엇인가?
- 동시 만료 시간과 최대 RSS에서 어떤 결론을 낼 수 있나?

[문항별 답변](../evaluation/answers.md) · [모의 평가 질문](../evaluation/rehearsal.md)

---

### 기존 발표 순서 유지 — 구조 개선 근거 참고

새 슬라이드를 요구하는 내용이 아니라 앞의 기존 10개 슬라이드 발표자 근거를 보강하는 연결 목록이다.

- 기술 선택과 아키텍처(02~03): [실제 구조도](../../assets/diagrams/architecture.md) · [객체 모델](../design/data-model.md) · [클래스 관계](../design/class-design.md).
- 핵심 명령 구현·시연: [명령별 처리 흐름](../design/command-flow.md) · [명령 명세](../design/command-spec.md).
- 기능 검증과 성능: [신규 72개 시험 및 1천/1만/10만 건 관측](../evidence/verification.md).
- 한계와 질의응답: [복잡도](../design/complexity.md) · [정합성](../design/invariants.md) · [17문항 추적표](../evaluation/traceability.md).
