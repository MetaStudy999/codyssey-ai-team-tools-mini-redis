# B5-1 제2장. 개발환경과 저장 엔진 설계

> 교안 V1.1 · 초판 환경 예제. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다.

[제1장](./01-mission-and-memory-store.md) · [미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제2장 실습](../labs/02-environment-and-engine-design.md) · [평가 원문](../evaluation/criteria.md)

## 학습 목표
- Python 3.8 이상과 격리 가상환경을 확인한다.
- 자료구조·저장 엔진·CLI의 책임과 데이터 흐름을 설명한다.
- 금지 자료형을 구분하고 복잡도 및 단위 시험 계획을 작성한다.

준비: 제1장 개념, Git 저장소, Python 3.8 이상. 설치는 별도 승인 환경에서 수행한다.

## 2.1 Python 3.8 이상 및 실행 환경 확인

공식 미션은 Python 3.8 이상을 요구한다. 3.8은 하한이지 반드시 설치할 버전은 아니다. 현재 지원되는 Python을 선택하되 3.8 호환을 표방하려면 그 버전에서도 시험한다. 가상환경(Virtual Environment, venv)은 프로젝트별 파이썬 패키지와 실행 경로를 분리한다. 시스템 파이썬을 변경하거나 sudo pip를 실행할 필요가 없다.

기본 자료구조 및 CLI는 외부 패키지 없이 구현할 수 있는 설계를 권장한다. Python 표준 unittest를 시험에 활용할 수 있으나 실제 구현의 제한 자료형을 우회하는 용도로 사용하지 않는다.

## 2.2 모듈 분리와 엔진·CLI 인터페이스

공식 제약에 따라 해시맵, 이중 연결 리스트, 힙을 독립 파일로 분리한다. 아래는 목표 설계 후보이며 아직 존재하는 파일 목록이 아니다.

```text
main.py                  # 프로그램 시작
mini_redis/
  linked_list.py         # prev/next 노드, 최근 사용 순서
  hash_map.py            # 직접 해시, 체이닝, 리사이즈
  min_heap.py            # 만료 시각 우선순위
  engine.py              # 명령과 자료구조 간 일관성
  cli.py                 # 입력, 명령 파싱, 결과 출력
tests/                   # 자료구조/엔진/CLI 시험
```

| 모듈 | 계약(입력·출력의 약속) |
|---|---|
| 리스트 | 참조한 노드를 O(1)로 이동·삭제; 빈/단일 노드 처리 |
| 해시맵 | put/get/remove/contains/keys/size; 충돌 및 확장 |
| 최소 힙 | push/pop/peek/size; heapify up/down |
| 엔진 | 키/값·노드·만료·메모리 통계를 일관되게 갱신 |
| CLI | 명령과 인자 파싱, 엔진 호출, 원문의 오류/출력 형태 |

```mermaid
flowchart TD
 A[main과 CLI] --> B[저장 엔진]
 B --> C[직접 구현 해시맵]
 B --> D[직접 구현 이중 연결 리스트]
 B --> E[직접 구현 최소 힙]
 B --> F[메모리 카운터와 응답]
```

키 하나를 GET할 때 엔진은 먼저 만료를 확인하고 존재하는 값의 노드 순서를 갱신한다. 자료구조가 스스로 CLI 문자열을 출력하게 만들면 재사용과 시험이 어렵다. CLI와 엔진을 분리하면 입력 없이 엔진을 직접 시험할 수 있다. 실제 함수 시그니처와 오류 처리 방식은 각 구현 장에서 확정한다.

## 2.3 내장 dict/set/collections 금지 및 허용 저장소 범위

공식 원문은 dict, set, collections 사용을 금지하며, 고정 길이 배열·인덱스 접근 수준의 저장소를 제한적으로 허용한다. 따라서 해시맵은 직접 버킷 및 충돌 구조를 만들고, LRU는 내장 OrderedDict 같은 컬렉션으로 대체하지 않는다. heapq로 힙 알고리즘 자체를 대체하지 않는다.

| 사례 | 판단 |
|---|---|
| [None] * capacity로 고정 버킷 배열 생성 | 저장소의 제한적 사용 후보 |
| 인덱스로 읽고 직접 노드 연결 | 직접 구현 |
| dict로 키-값 조회를 대체 | 금지 |
| set으로 키 중복 추적을 대체 | 금지 |
| collections.OrderedDict로 LRU 구현 | 금지 |

시험·문서 예제도 금지된 컬렉션으로 필수 로직을 대체하지 않는다. 배열 사용이 허용된다는 것이 내장 리스트의 모든 고수준 기능을 자료구조 구현 대신 사용해도 된다는 뜻은 아니다.

## 2.4 시간복잡도·테스트·문서화 기초

시간복잡도는 입력 크기 n 증가에 따라 필요한 연산이 어떻게 늘어나는지를 설명한다. 실행 초를 보장하는 숫자는 아니다.

| 연산 | 목표 또는 일반 성질 |
|---|---|
| 배열 인덱스 조회 | O(1) |
| 연결 리스트 노드 참조 기반 이동 | O(1) |
| 해시맵 조회 | 평균 O(1), 충돌 집중 시 최악 O(n) |
| 해시맵 확장 | 해당 시점 O(n), 분할 상환 비용 별도 |
| 최소 힙 peek | O(1) |
| 최소 힙 삽입/제거 | O(log n) |
| 모든 키 출력 | 출력 수에 비례 |

시험은 정상 입력, 빈 자료구조, 단일 노드, 충돌, 부하율 0.75 경계, 만료 재설정, 메모리 한도 초과 및 오류를 분리한다. 각 함수 문서 문자열(Docstring)에는 목적·입력·출력·제약·부작용을 기록한다. 시간 측정은 입력 크기·환경·반복 횟수와 함께 기록하며 측정 전 성능 수치를 주장하지 않는다.

제2장에서는 목표 구조와 시험 설계만 준비한다. 제3장부터 실제 자료구조를 구현한다.

## 평가 연결

[B5-1-E05](../evaluation/EVALUATION_GUIDE.md#b5-1-e05) · [B5-1-E06](../evaluation/EVALUATION_GUIDE.md#b5-1-e06) · [B5-1-E07](../evaluation/EVALUATION_GUIDE.md#b5-1-e07) · [B5-1-E08](../evaluation/EVALUATION_GUIDE.md#b5-1-e08) · [B5-1-E09](../evaluation/EVALUATION_GUIDE.md#b5-1-e09) · [B5-1-E10](../evaluation/EVALUATION_GUIDE.md#b5-1-e10) · [B5-1-E11](../evaluation/EVALUATION_GUIDE.md#b5-1-e11) · [B5-1-E12](../evaluation/EVALUATION_GUIDE.md#b5-1-e12) · [B5-1-E13](../evaluation/EVALUATION_GUIDE.md#b5-1-e13) · [B5-1-E14](../evaluation/EVALUATION_GUIDE.md#b5-1-e14) · [B5-1-E16](../evaluation/EVALUATION_GUIDE.md#b5-1-e16)

본 장은 설계·기초 준비와 관련된다. 기존 추적표의 구현/검증 장은 유지한다. 필요한 근거: 실제 환경과 버전, 설계도, 소스 및 시험 기록. [추적표](../evaluation/traceability.md). 현행 답변과 통합 시험 기록이 있으며 Python 3.8/3.12 환경 검증을 완료했다. 학습자 환경은 별도 확인한다.

## 이해 확인

### 문제 1. 왜 자료구조 모듈을 분리하는가?

<details><summary>정답 확인</summary>

독립적으로 구현 및 시험하고 엔진이 상태를 조정하도록 하기 위해서다.

</details>

### 문제 2. dict로 해시맵을 구현해도 되는가?

<details><summary>정답 확인</summary>

미션 5-1에서는 금지다.

</details>

### 문제 3. 해시맵 조회가 항상 O(1)인가?

<details><summary>정답 확인</summary>

평균적 성질이며 충돌과 확장의 최악 비용은 별도다.

</details>

### 문제 4. 교육용 바이트 시험 성공이 Mini Redis 성공을 뜻하는가?

<details><summary>정답 확인</summary>

아니다. 실제 명령·자료구조·연계 시험이 필요하다.

</details>

## 다음 장

제3장. 이중 연결 리스트 직접 구현. 환경 점검과 자료구조 설계 이해 후 진행한다.
