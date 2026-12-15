# B5-1 제1장. 미션 이해와 메모리 저장소의 원리

> 교안 V1.1 · 초판 개념 예시. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다.

[미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제1장 실습](../labs/01-mission-and-memory-store.md) · [평가 원문](../evaluation/criteria.md)

**학습 목표**
- Mini Redis의 필수 명령 10종과 구현 범위를 설명한다.
- 해시맵·이중 연결 리스트·최소 힙의 역할을 구분한다.
- LRU·TTL·메모리 제한의 차이를 예제 값으로 설명한다.

준비: 미션 원문, 평가 안내, 저장소 및 기본 터미널 개념. 새 환경 설치는 후속 장에서 수행한다.

## 1.1 Redis의 활용과 Mini Redis의 필수 구현 범위

메모리 기반 키-값 저장소(In-Memory Key-Value Store)는 데이터를 메모리에 보관하고 키로 값을 찾는 시스템이다. 예를 들어 user:1이라는 키에 Alice라는 값을 저장할 수 있다. Redis는 캐시, 세션 저장소, 메시징 등에 활용된다. 이번 미션은 실제 Redis 전체를 복제하는 것이 아니라 그 핵심 자료구조와 동작을 직접 학습하는 것이다. 공식 학습시간은 80시간이다.

| 필수 명령 | 역할 |
|---|---|
| SET / GET | 저장 및 조회; 성공 시 LRU 순서 갱신 |
| DEL / EXISTS | 삭제 및 존재 확인 |
| DBSIZE / KEYS | 전체 키 수 및 키 목록 |
| CONFIG SET maxmemory / INFO memory | 메모리 제한 설정 및 사용 현황 |
| EXPIRE / TTL | 만료 시간 설정 및 남은 시간 |

합계 10종이다. 명령줄 인터페이스(Command Line Interface, CLI)에서 읽기·평가·출력 반복(Read-Eval-Print Loop, REPL)을 제공하고 exit/quit으로 종료한다.

필수 제약: Python 3.8 이상, dict/set/collections 사용 금지, 해시맵·이중 연결 리스트·최소 힙 독립 모듈 직접 구현. 고정 길이 배열/인덱스 접근은 원문 허용 범위에서 사용한다. 네트워크, 영속성, 복잡 자료형, 동시성은 필수 범위가 아니다. 동적 배열, 스택·큐·덱 문서, 이진 트리, BST, Pub/Sub는 선택 과제다.

## 1.2 키-값 저장소와 해시맵·리스트·힙의 역할

| 자료구조 | 쉬운 비유 | 실제 역할 |
|---|---|---|
| 해시맵(Hash Map) | 사물함 번호로 물건을 찾기 | 키→값 및 LRU 노드 참조 조회 |
| 이중 연결 리스트(Doubly Linked List, DLL) | 앞뒤로 연결된 줄 | 최근 사용 순서와 노드 이동 |
| 최소 힙(Min Heap) | 가장 빠른 마감 시간부터 정리한 일정표 | 가장 이른 만료 시각 조회 |

해시 함수는 키를 버킷 위치로 변환한다. 충돌한 키는 체이닝으로 구분하고, 부하율 0.75 초과 시 버킷을 두 배 확장한다. 평균적인 조회는 O(1)이지만 충돌이 집중되면 비용이 늘어난다.

이중 연결 리스트는 prev/next/data 필드와 머리·꼬리 참조를 이용한다. 노드 위치를 알고 있을 때 삽입·삭제·이동이 O(1)이다. 값을 찾아야 한다면 탐색 비용은 별도다. 최소 힙은 루트에 최소값을 유지하여 peek O(1), 삽입·제거 O(log n)의 비용으로 만료를 관리하는 데 적합하다.

```mermaid
flowchart TD
 A[CLI REPL] --> B[저장 엔진]
 B --> C[해시맵 키 조회]
 B --> D[이중 연결 리스트 LRU]
 B --> E[최소 힙 TTL]
 C --> F[Redis 스타일 응답]
 D --> F
 E --> F
```

구성도는 목표 설계이며 실제 코드가 완성되었다는 뜻이 아니다. 내장 dict 또는 실제 Redis를 사용하는 방식은 일반 개발에서는 유용하지만, 이 미션의 자료구조 직접 구현 요구를 만족하지 못한다.

## 1.3 LRU·TTL·메모리 한도의 전체 처리 흐름

- 최근에 가장 오래 사용하지 않은 항목 제거(Least Recently Used, LRU): 성공한 SET/GET으로 사용 순서를 갱신하고 한도 초과 시 오래된 키부터 제거한다.
- 유효 기간(Time To Live, TTL): EXPIRE로 만료 시간을 설정하고 TTL로 남은 초를 조회한다. 없는 키는 -2, 만료 시간이 없는 키는 -1이다.
- 메모리 제한: used_memory는 UTF-8 키와 값의 바이트 합이며 자료구조 오버헤드는 제외한다. maxmemory=0은 무제한이다.

### 공식 예제 계산

| 엔트리 | 키 바이트 | 값 바이트 | 합계 |
|---|---:|---:|---:|
| user:1 / Alice | 6 | 5 | 11 |
| user:2 / Bob | 6 | 3 | 9 |
| user:3 / Charlie | 6 | 7 | 13 |
| 전체 | | | 33 |

한도가 30바이트이고 순서가 변경되지 않았다면 user:1을 제거하여 22바이트가 된다. evicted_keys는 1이다. 이것은 원문 예제의 계산이지 실제 프로그램 시험 결과가 아니다.

GET은 먼저 만료 여부를 확인한다. 만료되었으면 데이터와 관련 구조에서 제거하고 (nil)을 반환하며 LRU 갱신은 하지 않는다. SET으로 기존 키를 덮어쓰면 기존 TTL을 제거한다. DEL은 데이터/TTL/LRU를 함께 정리한다. 한 엔트리 자체가 한도를 초과하면 저장하지 않고 OOM 오류를 반환한다. 선택 설계인 지연 삭제(lazy deletion)를 사용하더라도 이미 만료되거나 재설정된 키를 잘못 제거해서는 안 된다.

실제 자료구조 구현, 명령 파서, 메모리 관리, 만료 및 시험은 후속 장에서 순서대로 수행한다.

## 평가와 연결

[B5-1-E01](../evaluation/EVALUATION_GUIDE.md#b5-1-e01) · [B5-1-E02](../evaluation/EVALUATION_GUIDE.md#b5-1-e02) · [B5-1-E03](../evaluation/EVALUATION_GUIDE.md#b5-1-e03) · [B5-1-E04](../evaluation/EVALUATION_GUIDE.md#b5-1-e04) · [B5-1-E10](../evaluation/EVALUATION_GUIDE.md#b5-1-e10) · [B5-1-E11](../evaluation/EVALUATION_GUIDE.md#b5-1-e11) · [B5-1-E12](../evaluation/EVALUATION_GUIDE.md#b5-1-e12) · [B5-1-E13](../evaluation/EVALUATION_GUIDE.md#b5-1-e13) · [B5-1-E14](../evaluation/EVALUATION_GUIDE.md#b5-1-e14)

위 ID는 본 장에서 기초 개념을 준비할 관련 평가 문항이며 기존 추적표의 실제 구현/검증 장은 유지한다. [공식 추적표](../evaluation/traceability.md)에서 시험 조건을 확인한다. 현행 답변·실행 증거는 추적표에서 확인한다. 공식 재평가 및 학습자 직접 재현만 별도 확인한다.

## 이해 확인 및 핵심 요약

### 문제 1. 왜 해시맵과 이중 연결 리스트를 함께 쓰는가?

<details><summary>정답 확인</summary>

해시맵은 키와 노드를 평균적으로 빠르게 찾고, 리스트는 참조한 노드의 순서를 O(1)로 바꾼다.

</details>

### 문제 2. TTL과 LRU는 무엇이 다른가?

<details><summary>정답 확인</summary>

TTL은 지정된 시간 만료, LRU는 메모리 초과 시 최근 사용 순서에 따른 제거다.

</details>

### 문제 3. 원문 예제 33바이트에서 user:1을 제거하면?

<details><summary>정답 확인</summary>

33-11=22바이트다.

</details>

### 문제 4. 만료된 키를 GET하면?

<details><summary>정답 확인</summary>

먼저 삭제하고 (nil)을 반환하며 LRU를 갱신하지 않는다.

</details>

## 다음 장

제2장. 개발환경과 저장 엔진 설계. 먼저 [실습](../labs/01-mission-and-memory-store.md)을 직접 실행하고 이해 확인 문제를 자신의 말로 답한다. 이 장의 완료는 본 미션 구현 완료가 아니다.
