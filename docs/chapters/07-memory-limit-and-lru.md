# B5-1 제7장. 메모리 제한과 LRU 자동 제거

> 교안 V1.1 · 초판 독립 예제 10/10 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다.

[제6장](06-string-engine-and-commands.md) · [공식 미션](../mission.md) · [실습](../labs/07-memory-limit-and-lru.md)

## 학습 목표

- UTF-8 바이트를 기준으로 메모리를 계산한다.
- 메모리 한도, 최근 사용 순서, 자동 제거의 관계를 설명한다.
- 덮어쓰기·삭제·만료·OOM 발생 시 일관성을 검증한다.

## 7.1 UTF-8 키/값 바이트 합산 및 오버헤드 제외

공식 산정식은 모든 유효 엔트리의 UTF-8 키 바이트와 값 바이트의 합이다. 문자열 한 글자와 한 바이트는 다르다. 예를 들어 '한'은 UTF-8 3바이트, '값'도 3바이트로 합계 6이다. 리스트 노드, 해시 버킷, 포인터, Python 객체 등의 오버헤드는 공식 used_memory에서 제외한다. 따라서 실제 운영체제 RSS와 동일하지 않다.

## 7.2 CONFIG SET maxmemory·0 무제한

CONFIG SET maxmemory bytes는 0 이상의 정수를 설정한다. 0이면 무제한이다. 음수, 소수, 잘못된 정수는 공식 오류 형식으로 거부한다. 본 예제는 한도를 낮추는 CONFIG 순간에도 즉시 제거하는 정책을 선택했다. 공식 필수 조건은 SET 이후 초과 제거이며, 즉시 축소 정책은 추가 설계 선택이다.

현행 CONFIG 축소는 ① 정수 확인 ② 이미 만료된 키 정리 ③ maxmemory 변경 ④ 한도 이하가 될 때까지 LRU 꼬리 삭제. 예: a/x, b/y, c/z를 순서대로 저장하면 6바이트다. maxmemory를 2로 축소하면 a,b를 즉시 제거하고 c만 남으며 used_memory=2, evicted_keys=2이다. 0은 무제한이다.

## 7.3 해시맵과 리스트 노드 참조를 결합한 사용 순서 관리

해시맵(Hash Map)이 Entry를 찾고 Entry의 노드 참조로 이중 연결 리스트(DLL)를 갱신한다. 리스트 머리(head)는 가장 최근 사용(MRU), 꼬리(tail)는 가장 오래 미사용(LRU, Least Recently Used)이다. GET 성공과 SET 성공만 머리로 이동시킨다. 없는 키 GET이나 EXISTS는 이동하지 않는다.

```mermaid
flowchart LR
 A[키] --> B[HashMap Entry]
 B --> C[노드 참조]
 C --> D[DLL head MRU]
 E[메모리 초과] --> F[DLL tail LRU]
 F --> G[삭제 및 사용량 차감]
```

균등한 해시 분포와 제한된 키 길이에서 평균 조회 O(1), 노드 이동 O(1)이다. 키 길이, 체인 충돌, 재해싱, 다수 제거 및 만료 정리 비용은 별도다. 항상 O(1)이라고 단정하지 않는다.

평균 O(1) 조회는 적절한 해시 분포와 제한된 키 길이 조건이다. 충돌 최악은 O(n), 키 해시 계산은 키 바이트 길이에 비례한다. 노드 참조가 있는 리스트 이동은 O(1)이며 둘을 혼동하지 않는다.

## 7.4 초과 시 LRU 제거·evicted_keys 누적·단일 엔트리 OOM

1. 기한이 지난 엔트리를 먼저 정리한다.
2. 새 키+값 바이트 자체가 양수 한도를 초과하면 OOM 오류를 반환한다. 기존 값과 순서를 보존한다(이미 만료된 키 정리는 예외).
3. 신규 저장 또는 덮어쓰기를 하고 사용량을 갱신한다.
4. 한도 초과 상태면 리스트 꼬리부터 삭제하며 evicted_keys를 하나씩 증가시킨다.
5. 한도 이하가 되면 중단한다.

OOM(Out of Memory)은 이 미션에서는 논리적 한도에 대한 오류이며 실제 OS 메모리 고갈을 일으키지 않는다. DEL 및 TTL 만료는 자동 메모리 제거와 구분하므로 evicted_keys를 증가시키지 않는다. 덮어쓰기는 이전 값의 바이트를 차감하고 TTL을 초기화한다. 삭제는 부모 엔진의 _delete를 재사용하여 리스트와 맵, 만료 상태를 일관되게 제거한다.

## 7.5 INFO memory 및 메모리 경계 검증

| 원문 예시 키/값 | 바이트 |
|---|---:|
| user:1 / Alice | 11 |
| user:2 / Bob | 9 |
| user:3 / Charlie | 13 |

합계 33이 30을 넘으므로 가장 오래된 user:1(11)을 제거하면 22가 된다. INFO memory는 used_memory:22, maxmemory:30, evicted_keys:1이다. 한도와 정확히 같은 경우에는 제거하지 않는다.

사용 빈도 기반 제거(LFU)는 최근 시각 대신 빈도를 관리해야 하므로 빈도별 자료구조가 추가로 필요할 수 있다. 10만 건의 병목은 해시 충돌, 힙의 오래된 항목, 실제 메모리 오버헤드 등을 측정해야 판단 가능하다. 오버헤드 포함 모델로 바꾼다면 자료형·런타임·측정 단위를 통일해야 공정하게 비교할 수 있다. 이는 확장 설명이며 공식 계산식을 변경하지 않는다.

**회계 예시(E03·E13):** INFO memory는 used_memory, maxmemory, evicted_keys 순으로 각 한 줄씩 출력한다(필드 뒤 콜론, 내부 개행).

| 사건 | used_memory 변화 | evicted_keys 변화 |
|---|---|---|
| 새 SET a x | +2 | 0 |
| a를 xy로 덮어쓰기 | -2+3=+1 | 0 |
| DEL 또는 TTL 만료 | 해당 키·값 바이트 차감 | 0 |
| 한도 초과 자동 제거 | 제거된 키·값 바이트 차감 | 제거마다 +1 |
| 단일 항목 OOM | 기존 항목 변경 없음(선행 만료 정리 제외) | 0 |

공식 논리 바이트는 실제 프로세스 물리 메모리(RSS)와 다르다. 예를 들어 a/x는 공식 2바이트지만 Python 객체·노드·버킷 등의 비용을 포함하면 더 커질 수 있다. [실제 메모리 측정](../evidence/captures/repeated-benchmark.json).

## 평가 연결

[B5-1-E02](../evaluation/EVALUATION_GUIDE.md#b5-1-e02) · [B5-1-E03](../evaluation/EVALUATION_GUIDE.md#b5-1-e03) · [B5-1-E05](../evaluation/EVALUATION_GUIDE.md#b5-1-e05) · [B5-1-E10](../evaluation/EVALUATION_GUIDE.md#b5-1-e10) · [B5-1-E11](../evaluation/EVALUATION_GUIDE.md#b5-1-e11) · [B5-1-E13](../evaluation/EVALUATION_GUIDE.md#b5-1-e13) · [B5-1-E14](../evaluation/EVALUATION_GUIDE.md#b5-1-e14) · [B5-1-E15](../evaluation/EVALUATION_GUIDE.md#b5-1-e15) · [B5-1-E16](../evaluation/EVALUATION_GUIDE.md#b5-1-e16) · [B5-1-E17](../evaluation/EVALUATION_GUIDE.md#b5-1-e17)

E02/E03/E13은 원문 예제 및 메모리 회계 시험으로 설명한다. E10/E11/E14는 자료구조 연계, E05는 오류, E15~E17은 확장 질문이다. [추적표](../evaluation/traceability.md) 원문 및 상태를 유지한다.

## 이해 확인

1. 왜 한글 한 글자가 1바이트가 아닌가? — UTF-8 인코딩에 따라 여러 바이트다.
2. 한도와 사용량이 같으면? — 제거하지 않는다.
3. 만료 삭제도 evicted_keys에 포함되는가? — 아니다.
4. 기존 키를 덮어쓸 때 OOM이면? — 이 예제는 기존 값을 유지한다.
5. 모든 LRU 명령이 항상 O(1)인가? — 충돌·다중 제거·만료 비용이 있다.

## 다음 장

제8장. 최소 힙 기반 TTL과 일관성 관리.
