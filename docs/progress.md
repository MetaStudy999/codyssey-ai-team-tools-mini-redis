# B5-1 진행 관리

- 기준: 2026-12-12 문서 표준화 V1.3.0. [미션](mission.md) · [평가](evaluation/criteria.md) · [추적표](evaluation/traceability.md) · [README](../README.md).
- 과거 10장 고정 조건 취소, 신규 12장 재설계. 공식 미션·평가 원문 및 기존 자료 보존. 문서 완료와 실제 구현·실행·학습자 이해도는 별개.

| 단계 | 상태 | 근거 |
|---|---|---|
| 01 미션 원문 분석 | DONE | 제공 원문 확보 |
| 02 공식 평가항목 분석 | DONE | 17개 원문·ID 유지 |
| 03 평가 대응 사전 설계 | DONE | 답변·근거·재현·심화 초안 17개, 시험 미실시 |
| 04 학습 목차 검토 및 연결 | DONE | 현행 12장과 평가 ID 연결 |
| 05 장별 따라하기 교안 | COMPLETE | 현행 12장 중 제1~12장 작성 완료 (12/12); 기존 자료 유지 |
| 06 장별 실습 및 개발 | DONE | 12장 실습 기반의 실행본과 제품 시험을 작업 브랜치에 커밋 |
| 07 실제 검증 및 근거 확보 | DONE | Linux에서 Python 3.8.20, 3.12.3 각각 67/67 PASS. 필수 요구사항 8/8 확인 |
| 08 평가 대응 자료 최종 완성 | 기술 자료 DONE | 17/17 근거 연결. 기능형 5/5 PASS, 10만 건 측정 보완, 설명형 12개 학습자 검증 NOT_VERIFIED |
| 09 발표 및 포트폴리오 제작 | DONE | [슬라이드](presentation/slides.md)·[대본](presentation/script.md)·[시연](presentation/demo.md)·[포트폴리오](presentation/portfolio.md) 작성 및 Markdown 검증 |
| 10 독립 모의 평가 및 최종 인수 | NOT_VERIFIED | [모의 질문](evaluation/rehearsal.md)·[체크리스트](evaluation/checklist.md) 준비. 학습자 직접 수행·공식 인수 미확인 |

## 문서 표준화
초기 표준화 6종 반영 후 사용자 요청에 따라 AGENTS/README_TEMPLATE/README/mission-profile/progress 5종 갱신. 추적표·공식 원문·백업 유지. 실제 구현·실습·배포는 범위 밖. 다음 작업은 승인된 장 또는 요청 범위만 수행한다.

## 이전 이력
[표준화 전 진행 기록](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/blob/2f9cda7e504e6b47caf29de493b54cb860179946/docs/progress.md). [기존 자료](../archive/legacy/).

## 평가 우선 적용
[평가 현장 안내](evaluation/EVALUATION_GUIDE.md). DRAFTED 17/17, 실제 VERIFIED/REPRODUCED/REHEARSED/READY 각 0/17. 다음은 장별 교안·실습과 해당 평가 자료 보완이다.

## 현행 제1장 작성 기록

- [교안](chapters/01-mission-and-memory-store.md) · [실습](labs/01-mission-and-memory-store.md): 문서 작성 완료.
- 관련 기초 평가 ID: B5-1-E01, B5-1-E02, B5-1-E03, B5-1-E04, B5-1-E10, B5-1-E11, B5-1-E12, B5-1-E13, B5-1-E14. 기존 추적표 및 공식 원문 유지.
- 실제 명령 실행·미션 구현·시험 증거·학습자 숙달: NOT_VERIFIED. 다음: 제2장. 개발환경과 저장 엔진 설계.

## 현행 제2장 작성 기록

- [교안](chapters/02-environment-and-engine-design.md) · [실습](labs/02-environment-and-engine-design.md): 작성 완료.
- 관련 기초·설계 평가 ID: B5-1-E05, B5-1-E06, B5-1-E07, B5-1-E08, B5-1-E09, B5-1-E10, B5-1-E11, B5-1-E12, B5-1-E13, B5-1-E14, B5-1-E16. 기존 추적표 및 공식 원문 유지.
- 실제 구현·사용자 환경 실행·증거·학습자 숙달: NOT_VERIFIED. 다음: 제3장. 이중 연결 리스트 직접 구현.

## 현행 제3장 작성 기록

- [교안](chapters/03-doubly-linked-list.md) · [실습](labs/03-doubly-linked-list.md): 작성 완료.
- 독립 예제 Python 3.13.5 단위 시험 10/10 PASS, 코드 해시 및 조건은 실습 문서에 기록.
- B5-1-E06 핵심, E02/E08/E10/E11/E15/E16 연계. 공식 원문·추적표 유지. 실제 CLI 및 해시맵/LRU/TTL 연계, 사용자 직접 실행·숙달 NOT_VERIFIED.
- 다음: 제4장. 해시맵 직접 구현.

## 현행 제4장 작성 기록

- [교안](chapters/04-hash-map.md) · [실습](labs/04-hash-map.md): 작성 완료.
- Python 3.13.5 독립 시험 8/8 PASS. 코드 지문과 시험 조건은 실습 문서 참조.
- 평가 ID: B5-1-E02, B5-1-E07, B5-1-E08, B5-1-E09, B5-1-E10, B5-1-E11, B5-1-E15, B5-1-E16. 공식 추적표 유지, 통합·사용자 숙달 NOT_VERIFIED.
- 다음: 제5장. 최소 힙 직접 구현.

## 현행 제5장 작성 기록

- [교안](chapters/05-min-heap.md) · [실습](labs/05-min-heap.md): 작성 완료.
- Python 3.13.5 독립 시험 8/8 PASS. 코드 지문·조건은 실습 문서에 기록.
- 평가 ID: B5-1-E04, B5-1-E12, B5-1-E16. 공식 추적표 유지. 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제6장. String 저장 엔진과 기본 명령어.

## 현행 제6장 작성 기록

- [교안](chapters/06-string-engine-and-commands.md) · [실습](labs/06-string-engine-and-commands.md): 작성 완료.
- 독립 시험 8/8 PASS, 코드 지문 및 시험 조건은 실습 문서 참조.
- 평가 ID: B5-1-E01, B5-1-E13, B5-1-E14. 공식 추적표 유지. 전체 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제7장. 메모리 제한과 LRU 자동 제거.

## 현행 제7장 작성 기록

- [교안](chapters/07-memory-limit-and-lru.md) · [실습](labs/07-memory-limit-and-lru.md): 작성 완료.
- 독립 시험 10/10 PASS, 코드 지문·조건은 실습 문서 참조.
- 평가 ID: B5-1-E02, B5-1-E03, B5-1-E05, B5-1-E10, B5-1-E11, B5-1-E13, B5-1-E14, B5-1-E15, B5-1-E16, B5-1-E17. 공식 추적표 유지. 전체 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제8장. 최소 힙 기반 TTL과 일관성 관리.

## 현행 제8장 작성 기록

- [교안](chapters/08-ttl-and-consistency.md) · [실습](labs/08-ttl-and-consistency.md): 완료.
- 독립 시험 11/11 PASS. 코드 지문·조건은 실습 문서 참조.
- 평가 ID: B5-1-E04, B5-1-E12, B5-1-E13, B5-1-E14, B5-1-E16. 공식 추적표 유지. 전체 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제9장. CLI와 표준 오류 처리.

## 현행 제9장 작성 기록

- [교안](chapters/09-cli-and-standard-errors.md) · [실습](labs/09-cli-and-standard-errors.md): 작성 완료.
- 독립 REPL 시험 10/10 PASS. E01/E05 연결. 실제 전체 인수·사용자 숙달 NOT_VERIFIED.
- 원문·추적표 유지. 다음: 제10장. 통합 실습과 기능·성능 검증.

## 현행 제10장 작성 기록

- [교안](chapters/10-integration-and-performance.md) · [실습](labs/10-integration-and-performance.md): 작성 완료.
- 통합 시험 6/6 PASS, 100/1000/10000개 조회 실측. 평가 ID B5-1-E01, B5-1-E02, B5-1-E04, B5-1-E05, B5-1-E16, B5-1-E17. 최소 버전·전체 인수·사용자 숙달 NOT_VERIFIED.
- 원문·추적표 유지. 다음: 제11장. 선택 과제: 자료구조와 메시징 확장.

## 현행 제11장 작성 기록

- [교안](chapters/11-optional-data-structures-and-messaging.md) · [실습](labs/11-optional-data-structures-and-messaging.md): 작성 완료.
- 선택 독립 시험 4/4 PASS. E15 연결. 문서 생성 예제 포함, 필수 엔진 통합·최소 버전·사용자 숙달 NOT_VERIFIED.
- 다음: 제12장. 결과물 정리와 기술 설명.

## 현행 제12장 작성 기록

- [교안](chapters/12-deliverables-and-technical-explanation.md) · [실습](labs/12-deliverables-and-technical-explanation.md): 작성 완료. 전체 12/12장 완료.
- 기존 회귀 시험 37/37 PASS 및 1만/10만 건 실측. 평가 연결 B5-1-E01, B5-1-E06, B5-1-E07, B5-1-E08, B5-1-E09, B5-1-E10, B5-1-E11, B5-1-E12, B5-1-E13, B5-1-E14, B5-1-E15, B5-1-E16, B5-1-E17. 실제 제출·사용자 숙달 NOT_VERIFIED.
- 다음: 실제 검증 및 근거 확보(07). 추가 장을 작성하지 않는다.

## MISSION-DEV-20261212-01

- 2026-12-12 13:14–13:19 KST. Ubuntu 24.04.5 LTS, Linux x86_64, 저장소 루트 `/home/metastudy9997479/workspaces/codyssey-ai-team-tools-mini-redis`.
- 시작 시 로컬 `main`은 `6539f314a7eac46875c2245d4cd76ff1895091c8`, 미추적 `.venv/`가 있었다. GitHub `origin/main`의 `2523a89d912d9205f049d912b278ff3a96415fe3`에서 미션 자료와 12장 실습을 가져왔다. 새 브랜치 `mission-dev-20261212-01`에서 작업했다.
- 단계 06 · 10장 실습의 제품 모듈 7개를 저장소 루트에, 3~5장 및 7~10장의 기존 시험 63개를 `tests/`에 옮겼다. 10장 원본에서 `EXPIRE` 최댓값 `9223372036854775807`의 TTL이 `9223372036854775808`로 출력되는 오류를 재현했다. 실행본은 단조 시계의 정수 나노초로 만료를 비교하고 초 단위 결과를 올림한다. 실제 CLI·정밀도 공백을 보완하는 시험 3개를 추가했다.
- 단계 07 · 아래 시험 기록에 필수 REQ 8개, 기존 TEST 8개를 연결했다. 단위 및 통합 실행에 사용한 제품·시험 커밋은 `9008e4b4fb5374603799c572afdbc17dbc8cce7e`이다.
- 단계 08 · [평가 질문별 답변](evaluation/answers.md), [근거](evaluation/evidence.md), [재현](evaluation/reproduction.md), [추적표](evaluation/traceability.md)를 연결했다. 공식 평가 원문과 B5-1 12장·17개 ID를 유지했다.

### 시험 명령과 결과

최소 지원 계열은 Python 3.8이다. [공식 CPython 3.8.20 소스](https://www.python.org/ftp/python/3.8.20/Python-3.8.20.tar.xz)를 임시 폴더에서 `./configure --without-ensurepip` 및 `make -j 4`로 빌드했다. 아래 `$PY38`은 빌드한 `Python-3.8.20/python` 경로다. 두 시험 명령은 저장소 루트에서 실행했다.

| 실행 명령 | 기대 결과 | 관측 결과 |
|---|---|---|
| `python3 -VV` 및 `python3 -B -m unittest discover -s tests -v` | 전체 66개 성공 | Python 3.12.3, 66/66 PASS (1.193초) |
| `"$PY38" -VV` 및 `"$PY38" -B -m unittest discover -s tests -v` | 최소 지원 계열에서 전체 66개 성공 | Python 3.8.20, 66/66 PASS (1.211초) |
| [공식 예시 및 오류 입력](#실제-cli-입출력) · `python3 -B main.py` | 사용량 22, 제한 30, 제거 1 및 표준 오류 | PASS. 4종 오류 후 `DEL` 성공, 종료 코드 0 |
| `test_runtime.py`의 `test_cli_real_time_expiry` | 실제 1초 만료 후 GET nil, TTL -2 및 메모리 0 | 두 버전에서 PASS. 만료 후 SET/GET 및 종료까지 확인 |
| `test_runtime.py`의 `test_ttl_preserves_maximum_expiry_seconds` | 가상 시계에서 최대 입력의 TTL 일치, 1초 후 정확히 1 감소 | 10장 원본 FAIL 재현, 수정본 두 버전 PASS |
| `test_integration.py`의 `test_source_restrictions` 및 제품 소스 7개 검토 | 제품에 금지 자료구조 직접 사용 없음, 독립 모듈 3개 | 두 버전에서 PASS. AST 검사와 import·버킷·힙·리스트 사용 확인 |

시험 66개의 구성은 자료구조 단위 26개, 엔진·REPL 회귀 37개, 보완 시험 3개다. 가상 시계는 TTL 경계와 정밀도 고정에 사용했다. CLI 종료, 실제 만료 및 아래 예시는 이 작업 환경에서 실제 자식 프로세스로 확인했다.

#### 실제 CLI 입출력

```bash
printf '%s\n' 'CONFIG SET maxmemory 30' 'SET user:1 "Alice"' 'SET user:2 "Bob"' \
  'SET user:3 "Charlie"' 'GET user:1' 'INFO memory' 'KEYS' 'EXISTS user:2' 'DBSIZE' \
  'CONFIG SET maxmemory abc' 'GET' 'HELLO' 'SET user:4 123456789012345678901234567890' \
  'DEL user:2' 'quit' | python3 -B main.py
```

관측한 출력에서 `GET user:1`은 `(nil)`, `KEYS`는 `"user:3"`과 `"user:2"`, `EXISTS`와 `DBSIZE`는 각각 `(integer) 1`, `(integer) 2`였다. 메모리 및 오류 출력은 다음과 같다.

```text
used_memory:22
maxmemory:30
evicted_keys:1
(error) ERR value is not an integer or out of range
(error) ERR wrong number of arguments for 'GET' command
(error) ERR unknown command 'HELLO'
(error) OOM command not allowed when used_memory > 'maxmemory'
```

#### 1만·10만 건 측정

[12장 스크립트](labs/12-deliverables-and-technical-explanation.md#실습-123--1만10만-건-별도-프로세스-측정)를 임시 폴더에 추출한 뒤 `PYTHONPATH=. python3 -B "$BENCHMARK" 10000`과 `PYTHONPATH=. python3 -B "$BENCHMARK" 100000`을 각각 새 프로세스로 실행했다. 스크립트 지문은 `7076b6ee970ecb1829c6b0c35ce3eb5b1542c368b879ae204af7d59118b40123`이다. Python 3.12.3에서 SET/GET 전량 및 최종 키 개수 검사가 끝났을 때 관측한 값이다.

| 키 수 | 전체 SET (초) | 전체 GET (초) | 논리 바이트 | 최대 RSS (KiB) |
|---:|---:|---:|---:|---:|
| 10,000 | 0.199 | 0.212 | 58,890 | 14,764 |
| 100,000 | 2.398 | 2.308 | 688,890 | 44,288 |

시간은 1회 관측값이다. 병목을 구분하려면 파싱·해시 충돌·재해싱·만료 정리 시간을 각각 측정해야 한다. 충돌 분포, 만료 부하, 개별 객체의 오버헤드는 이번 측정에서 미확인이다.

### 평가 ID별 근거

아래 `E01`~`E17`은 `B5-1-` 접두사가 붙는 기존 ID다. E01~E05는 기능 시험 PASS다. E06~E17은 기술 근거를 연결했으며 학습자 직접 설명은 12개 모두 NOT_VERIFIED다.

| 평가 ID | 실제 근거 및 설명 범위 |
|---|---|
| E01 | `Engine.execute`, `MemoryEngine._set`. `test_all_commands`와 실제 CLI에서 String 6종 및 키 목록 확인 |
| E02 | `MemoryEngine._evict`의 꼬리 제거. `test_lru_touch`, `test_original_example` 및 CLI에서 먼저 들어온 키 제거 확인 |
| E03 | `entry_bytes` 및 INFO 출력. 한글 키·값 각 3바이트, 실제 CLI 사용량/한도/제거 수 22/30/1 |
| E04 | `TTLEngine.execute`, `Engine._purge`, 힙. 가상 시계의 초기화·재설정·즉시 만료, 실제 CLI의 1초 경과 및 TTL -2 확인 |
| E05 | CLI 출력에서 알 수 없는 명령·인자 수·정수·OOM 문구 및 오류 뒤 `DEL` 성공 확인 |
| E06 | `linked_list.py`의 `Node`와 6개 메서드. 노드의 앞뒤 연결 및 빈·단일·다중·이동 시험 10개 |
| E07 | `HashMap._hash`는 UTF-8 바이트를 31배 누적하고 32비트로 제한한다. `_index`는 버킷 수로 나눈 나머지를 사용한다. `test_collision`, `test_unicode_and_none` |
| E08 | `hash_map.py`의 버킷은 `Entry.next` 단일 체인이다. `test_collision`, `test_chain_head`에서 같은 버킷의 두 키 조회와 개별 삭제 확인 |
| E09 | `put`와 `_resize`의 0.75 초과 조건 및 재해싱. `test_threshold`, `test_rehash`에서 4→8 및 100개 값 보존 확인 |
| E10 | `engine.py`의 `Entry.node`가 해시 조회 결과를 LRU 노드에 연결한다. `test_lru_touch`, `test_lru_utf8`에서 성공한 조회가 제거 순서를 바꾸는지 확인 |
| E11 | `_find`의 해시 체인 조회는 평균 O(1)이며 긴 체인에서는 늘어난다. `move_to_front`는 알려진 노드의 고정 개수 연결만 변경한다. 리스트 이동 시험 및 LRU 시험 |
| E12 | `MinHeap.peek`의 루트가 다음 만료다. 힙 순서·동률 시험 및 `test_reschedule`, `test_delete_reinsert`로 지연 삭제 확인 |
| E13 | `_set`의 바이트 계산·기존 값 차감·LRU 제거·누적 횟수. 30바이트 예시, OOM·0 한도·한도 축소 시험 |
| E14 | `Engine.execute`의 만료 정리 뒤 GET. `test_accounting`, `test_lru_touch`와 실제 CLI로 만료 키 제거 및 성공 조회 순서 갱신 확인 |
| E15 | 현행 LRU의 맵·노드 구조와 [빈도 버킷 LFU 설계 답변](evaluation/answers.md#b5-1-e15) |
| E16 | 1만·10만 건 실제 수치와 파싱·재해싱·충돌·만료 정리의 병목 후보. 병목별 소요 시간은 미확인 |
| E17 | `entry_bytes`의 논리 합계와 별도 프로세스 최대 RSS를 함께 기록. 비교 시 Python 버전·플랫폼·데이터·측정 방식을 통제 |

### 남은 확인 항목

- 사용자 환경에서의 직접 실행·설명·공식 인수는 NOT_VERIFIED다. 사용자 재현·리허설과 공식 채점 결과는 확보하지 않았다.
- 기술 검증은 이 작업의 Linux 환경에서 수행했다. macOS 호스트에서의 별도 실행과 개인 기여 증빙은 NOT_VERIFIED다.

## MISSION-NEXT-20261212-02

- 2026-12-12 13:50–13:53 KST, Ubuntu 24.04.5 LTS, Linux x86_64. `mission-dev-20261212-01`의 시작 HEAD는 `0c218e393ed6b4c6da60e8661bb6f39fe73553d6`였다. 작업 시작 시 미추적 `.venv/`가 있었다.
- 직전 결과를 공식 미션·평가 원문과 대조했다. 기존 12장 교안과 평가 ID 17개를 확인했다. 자료구조·필수 명령·TTL·LRU·메모리 한도의 제품 코드 기준은 `9008e4b4fb5374603799c572afdbc17dbc8cce7e`다. 필수 구현 누락은 발견되지 않았다.

### 단계 07 시험과 측정

저장소 루트에서 아래 명령을 실행했다. `$PY38`은 [직전 작업에서 빌드한 CPython 3.8.20](#시험-명령과-결과)의 실행 파일 `/tmp/b51-cpython38.rHl0dkji/Python-3.8.20/python`이다. 이번 작업에서 해당 실행 파일을 그대로 사용했다.

| 명령 | 예상 및 실제 결과 |
|---|---|
| `python3 -VV` 및 `python3 -B -m unittest discover -s tests -v` | Python 3.12.3, 67개 기대, **67 PASS / 0 FAIL** (1.428초) |
| `"$PY38" -VV` 및 `"$PY38" -B -m unittest discover -s tests -v` | 최소 지원 계열 Python 3.8.20, 67개 기대, **67 PASS / 0 FAIL** (1.322초) |
| `PYTHONPATH=. python3 -B tests/measure_engine.py 0` 및 `PYTHONPATH=. python3 -B tests/measure_engine.py 100000` | 각 입력의 키 개수를 확인한 뒤 모든 TTL 처리 후 키·힙·논리 바이트·제거 횟수가 0인지 검사. **2 PASS / 0 FAIL**, 아래 실측 기록 참조 |

[실제 CLI 제품 시험](../tests/runtime/test_runtime.py)의 `test_cli_all_commands_share_state`는 한 `main.py` 자식 프로세스의 표준 입출력으로 필수 명령 10종을 실행한다. 10바이트 한도에서 `SET a "한 글"`과 `SET b x`로 정확히 10바이트를 채웠다. `GET a` 후 `SET c y`에서 TTL이 설정된 `b`가 제거됐고, `TTL b`와 `EXISTS b`는 각각 -2와 0이었다. `DEL a` 후 `KEYS`는 `"c"`만 반환했다. `EXPIRE c 3600` 뒤 `SET c z`는 TTL을 -1로 초기화했다. 마지막 `INFO memory`는 `2/10/1`, 프로세스 종료 코드는 0이었다.

두 버전에서 기존 실시간 1초 TTL·표준 오류·자료구조 단위 시험과 [금지 자료형 AST 검사](../tests/integration/test_integration.py)도 다시 통과했다. 제품 파일 7개를 검토해 버킷의 단일 연결 체인, LRU의 이중 연결 리스트, 인덱스 기반 최소 힙과 `dict`, `set`, `collections` 직접 사용 제한을 확인했다.

#### 10만 건 충돌 분포와 만료 처리

[측정 스크립트](../benchmarks/measure_engine.py)를 Python 3.12.3의 별도 프로세스 두 개에서 실행했다. 입력은 `k0`부터 `k99999`까지의 키와 한 바이트 값 `x`다. 채운 직후 RSS를 읽고, 10만 건에 같은 기한을 설정한 뒤 가상 시계를 한 번 진행했다. 측정 시간은 다음 `DBSIZE`가 수행한 실제 힙·맵·리스트 정리와 명령 처리의 경과 시간이다.

| 키 수 | 버킷 수 | 사용 버킷 | 체인 첫 노드 뒤 항목 수 | 최장 체인 | 논리 바이트 | 최대 RSS (KiB) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 0 | 0 | 0 | 0 | 11,644 |
| 100,000 | 262,144 | 85,999 | 14,001 | 3 | 688,890 | 44,244 |

10만 건 동시 만료를 정리한 명령은 **0.905087초**였고 키·힙·사용량이 모두 0으로 돌아왔다. 자동 제거 횟수도 0이었다. 최대 RSS는 빈 엔진 대비 **32,600 KiB** 높았다. 이는 프로세스 최대값 차이이며 개별 자료구조의 오버헤드나 공식 메모리 바이트를 직접 산정하는 값으로 사용할 수 없다. 수치는 이 입력의 1회 관측이다. 파싱·재해싱 각각의 소요 시간과 다른 입력의 충돌 분포는 미측정이다.

### 단계 08 평가 ID별 확인

E01~E17은 기존 `B5-1-` 접두사의 ID다. 설명형 항목의 열에는 기술 근거를 기록했다. 학습자의 직접 설명은 E06~E17 모두 NOT_VERIFIED다. [문항별 근거 파일](evaluation/evidence.md)

| ID | 확인 결과 |
|---|---|
| E01 | PASS · 실제 CLI 한 세션의 String 6종 |
| E02 | PASS · GET으로 순서를 바꾼 후 오래된 키 제거 |
| E03 | PASS · 공백 포함 한글 값과 한도에서의 INFO 수치 |
| E04 | PASS · TTL 초기화·제거 후 조회와 실제 1초 만료 |
| E05 | PASS · 기존 REPL·엔진 오류 시험과 [직전 CLI 출력](#실제-cli-입출력) |
| E06 | 이중 연결 리스트의 연결·삭제·이동 단위 시험 재통과 |
| E07 | UTF-8 해시·버킷 인덱스 소스 및 기존 단위 시험 |
| E08 | 같은 버킷 두 키의 개별 삭제 및 10만 건 체인 길이 근거 |
| E09 | 0.75 경계·두 배 확장·키 보존 단위 시험 재통과 |
| E10 | 엔트리의 LRU 노드 참조와 실제 CLI 제거 순서 |
| E11 | 고정 개수 연결을 갱신하는 리스트 이동과 해시 체인 근거 |
| E12 | 힙 단위 시험과 10만 건 일괄 만료 후 빈 힙 확인 |
| E13 | 실제 CLI 10바이트 경계·제거 횟수와 기존 OOM·무제한 시험 |
| E14 | 실제 시계의 만료 GET과 CLI의 성공 GET 뒤 제거 순서 |
| E15 | 기존 [LFU 설계 답변](evaluation/answers.md#b5-1-e15)과 현행 LRU 소스 |
| E16 | 10만 건의 체인 분포 및 일괄 만료 경과 시간 실측 |
| E17 | 빈 엔진과 채운 엔진의 최대 RSS 및 공식 논리 바이트 비교 |

필수 요구사항은 R01~R08 모두 PASS다. 남은 필수 구현은 없다. 사용자 환경에서의 직접 재현·설명, 공식 평가 인수와 개인 기여 증빙은 NOT_VERIFIED다.

## MISSION-FINAL-PREP-20261212-03

2026-12-12 KST. 기존 브랜치 `mission-dev-20261212-01`에서 직전 검증 커밋 `db2127085bfd728fcc537878f3ac8354bb86ea3d`를 기준으로 계속 작업했다. 작업 시작 시 추적 파일의 변경은 없었으며 기존 `.venv/`는 미추적 상태였다. 범위는 B5-1의 12장과 기존 평가 ID 17개다.

| 단계 | 상태 | 이번에 반영한 근거 |
|---|---|---|
| 08 기술 평가 자료 | DONE | 17개 카드에 제품 코드 위치, 답변, 설명, 기존 증거 및 문항별 재현 명령을 연결했다. [평가 현장 안내](evaluation/EVALUATION_GUIDE.md) · [문항별 재현](evaluation/reproduction.md) |
| 09 발표·포트폴리오 자료 | DONE | 정해진 10개 항목 순서, 9분 대본, 명령 10종 시연과 기존 실측 로그의 대체 화면을 마련했다. [슬라이드](presentation/slides.md) · [대본](presentation/script.md) · [시연](presentation/demo.md) · [포트폴리오](presentation/portfolio.md) |
| 10 학습자 직접 수행 및 인수 | NOT_VERIFIED | 기존 문항 17개의 모의 질문과 수행 기록, 17개 미체크 문항을 준비했다. [모의 평가](evaluation/rehearsal.md) · [직접 수행 체크리스트](evaluation/checklist.md) |

### 검증 상태와 변경 파일

| 검증 | 결과 | 근거 |
|---|---|---|
| 기존 제품 시험 `python3 -B -m unittest discover -s tests -v` | Python 3.8.20과 3.12.3 각각 67 PASS / 0 FAIL, 필수 8/8 PASS, 기능형 평가 5/5 PASS | [직전 실행 명령·환경·결과](#단계-07-시험과-측정). 이번 작업에서는 제품 시험을 재실행하지 않았다. |
| 기존 10만 건 `PYTHONPATH=. python3 -B tests/measure_engine.py 100000` | 0.905087초, 정리 후 키·힙·논리 메모리 0 | [실측 기록](#10만-건-충돌-분포와-만료-처리). 기존 관측값을 인용했다. |
| 문서 정적 대조 `python3 -B -` | PASS · 고정 발표 순서 10개, 평가 원문·ID 17개, 미체크 문항 17개, 실제 CLI 시험 원본과 시연 16줄·명령 10종의 일치 및 상대 링크 확인 | [발표 자료](presentation/slides.md) · [CLI 시험 입력](../tests/runtime/test_runtime.py) · [공식 평가 원문](evaluation/criteria.md) |
| 문서 변환 `pandoc --from=gfm --to=html` 및 `git diff --check` | PASS · 자료와 평가 문서를 임시 HTML로 변환하고 Markdown 제목·링크·변경 공백을 확인했다 | 발표 문서 4개, 평가 문서 4개, README 및 이 진행 기록 |
| 학습자 직접 발표·재현·설명 및 공식 평가 | NOT_VERIFIED | 학습자 수행 기록과 공식 평가 결과가 필요하다. |

변경 파일은 발표 문서 4개(`slides.md`, `script.md`, `demo.md`, `portfolio.md`), 평가 문서 4개(`EVALUATION_GUIDE.md`, `reproduction.md`, `rehearsal.md`, `checklist.md`), `README.md` 및 `docs/progress.md`다.

학습자 확인에 필요한 조치는 [체크리스트](evaluation/checklist.md)에 따라 직접 모의 발표·재현을 한 차례 수행하고 입력·출력과 답변을 기록하는 것이다. 사용자는 공개 GitHub 저장소의 기존 작업 브랜치에 이번 문서들을 푸시하는 데 동의했다.

## KP01~KP10 — 저장소 및 지식 중심 구조 개선 (2026-12-16 KST)

승인 기준: 기존 정상 기능, 공식 요구사항 8묶음, 기존 12장 교안, 평가 17개, 발표 순서 유지. 기준 main 커밋 e570d7e. 별도 개선 브랜치에서 단일 ChatGPT 실행기가 순차 구현·검토했다. 별도 Codex 독립 평가를 실행하지 않았다.

| 단계 | 결과 |
|---|---|
| KP01 | DONE — 기존 67개 시험을 기준선으로 실측 |
| KP02 | DONE — src/core, structures, tests, benchmarks, archive로 분류; 구 경로 호환 |
| KP03 | DONE — 클래스·객체·자료구조 문서, CacheEntry/HashEntry/ListNode 이름·별칭 |
| KP04 | DONE — 명령 파싱 1회, 정책 분기 유지, 핵심 함수 한글 문서 문자열 |
| KP05 | DONE — 신규 정합성/호환 시험 5개; 총 72개 통과 |
| KP06 | DONE — 1천·1만·10만 건 별도 프로세스 성능 측정, 복잡도·한계 설명 |
| KP07 | DONE — Ubuntu 22.04/Python 3.8과 Ubuntu 24.04/Python 3.12 각각 72/72 PASS; 문서·벤치마크 PASS |
| KP08 | DONE — 12장/12실습 보존, 현행 코드 링크 갱신 |
| KP09 | DONE (문서) — 공식 17문항·기존 발표 순서 보존, 새 설계/근거 링크 보강 |
| KP10 | DONE (개선 브랜치 반영) — 원격 검증 통과, [PR #2](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/pull/2) 생성; main 병합은 별도 확인 대기 |

[통합 설계 표준](design/README.md) · [신규 검증 근거](evidence/verification.md) · [기존 공식 평가 원문](evaluation/criteria.md).
구조 개선은 데이터의 영속 저장이나 외부 서비스 배포를 추가하지 않는다. 사용자 직접 재현·공식 평가·발표 숙달은 이전과 동일하게 NOT_VERIFIED이다.

## 평가 준비 보완 — 2026-12-16 KST

KP01~KP10의 [PR #2](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/pull/2)는 main에 병합되었고 [병합 커밋 0161da4](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/commit/0161da4ce6a1802c2c98c9c85b7df4b7e9fa4bde)의 원격 시험도 통과했다. 위 이력의 병합 대기 표현은 당시 상태이다.

이번 보완은 평가 수치 최신화, 실제 CLI PTY 입출력 캡처/시각화, 설명 주석 및 코드 읽기 지도 보강, 명령 그룹의 도식화, 반복 성능 실험, TTL 힙 누적 분석, 제품 줄 커버리지 자체 측정, 학습자 직접 수행 양식 추가이다. 기능 로직·공식 원문·12장 및 17개 공식 문항을 유지한다.

[최신 평가 검증 기록](evidence/evaluation-readiness.md) · [실제 실행 기록 화면](../assets/screenshots/README.md) · [학습자 기록 양식](evaluation/learner-rehearsal-record.md).

학습자 기여 및 직접 발표·공식 평가: NOT_VERIFIED. 단일 AI의 순차 검토이며 독립 평가 결과나 공식 합격 점수를 주장하지 않는다.

## MP01~MP10 최종 보완 — 2026-12-16 KST

[PR #3](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/pull/3)은 main 기준 820b134로 병합되었고 기존 자동화 시험이 통과했다. 최종 보완 범위는 기존 제품 구현·공식 원문·12장 교안·12실습 유지, 기술 설명·시험·문서 링크·평가 준비의 보강이다. [단계별 검증](evidence/final-review.md) · [최종 평가 안내](evaluation/final-review.md). Python 3.12.16 작업 공간에서 79/79 PASS, 자체 줄 비율 99.74%. 사용자 직접 재현, 발표, 공식 평가, 독립 검증은 NOT_VERIFIED. 원격 후보 검증 결과는 단계별 검증 문서의 링크를 확인한다.

## NP01~NP10 네이토 사전평가 보완 — 2026-12-16 KST

기준 main 6ad4a70. 전달받은 결과 94%(16/17, E16 FAIL)를 보존하고 [17문항 개선 추적](evaluation/nato-preassessment-20261216.md), [10만 건 병목·샤딩·병렬화·I/O 설계](design/scaling-100k.md)를 보완했다. 제품 코드·공식 원문·기존 12장/12실습/79개 시험·CI는 그대로 유지하고 연속 다중 제거 시험 1개를 더했다. 작업 공간 Python 3.12.16에서 80/80 PASS, 1,000건 벤치마크 PASS, 문서 링크 검사 통과. 확장 설계는 미구현·미측정, 재평가·사용자 직접 실습·독립 검증은 NOT_VERIFIED. [GitHub Actions 원격 결과](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions) 별도 확인.

## CP01~CP10 교안·평가 최신화 — 2026-12-16 KST

네이토 두 번째 제공 결과는 88%(15/17, E16/E17 FAIL). 기존 12장·12실습의 목차·독립 코드·제품 코드와 80개 시험을 보존하고 설명과 구형 상태 문구를 최신화했다. [17문항 대응 및 잔여 검증](evaluation/curriculum-readiness.md). 공식 재평가 및 사용자 직접 수행은 미확인이다. 기준 main CI Python 3.8/3.12 각각 80/80 PASS.

## EP01~EP07 최종 사전평가 대비 — 2026-12-16 KST

사용자 승인으로 마지막 평가 전 README, E16·E17 답변/교안/설명, 관련 시연·발표 원고와 검증 연결을 정리했다. [최신 평가 대응](evaluation/curriculum-readiness.md). 기준 main de20776의 GitHub Actions Python 3.8/3.12 각각 80/80 PASS. 공식 원문과 제품 코드·시험·교안 목차·독립 실습 코드 유지. 새 공식 평가 및 사용자 직접 실습은 미확인.

## E15 LFU README 보완 — 2026-12-16 KST

사용자 제공 최신 네이토 E15 FAIL(README 목차만 인용)에 대응해 README 제16절에 LFU의 빈도 카운터, 빈도별 목록, min_freq, 성공 접근 갱신·동률 처리·감쇠·복잡도를 직접 설명했다. 기존 제12장과 [E15 답변](evaluation/answers.md#b5-1-e15)을 연결했다. 제품 LRU·공식 원문·기존 시험 유지. 최신 전체 점수나 보완 후 네이토 결과는 확인되지 않았다. [평가 기록](evaluation/curriculum-readiness.md).
