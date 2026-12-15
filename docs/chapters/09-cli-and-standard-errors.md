# B5-1 제9장. CLI와 표준 오류 처리

> 교안 V1.1 · 초판 REPL 예제 10/10 PASS. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다.

[제8장](08-ttl-and-consistency.md) · [미션 원문](../mission.md) · [실습](../labs/09-cli-and-standard-errors.md)

## 학습 목표

- CLI와 REPL의 차이 및 반복 입력 흐름을 설명한다.
- 정상 명령과 잘못된 명령의 출력 계약을 재현한다.
- 종료·오류 후 반복 입력을 안전하게 처리한다.

## 9.1 REPL 및 mini-redis> 프롬프트

명령줄 인터페이스(Command Line Interface, CLI)는 텍스트 명령을 입력하는 화면이다. 읽기·평가·출력·반복(Read-Eval-Print Loop, REPL)은 한 세션에서 읽고 실행하고 결과를 출력한 뒤 다시 입력을 받는다. 미션의 프롬프트는 mini-redis> 이다. 제3~8장 자료구조와 TTLEngine을 한 번 생성하고 세션 끝까지 유지한다.

```mermaid
flowchart LR
 A[입력] --> B[파싱 및 검증]
 B --> C[TTL/메모리 엔진]
 C --> D[Redis 스타일 출력]
 D --> A
 A -->|exit/quit/EOF| E[종료]
```

## 9.2 명령 파싱·값/따옴표 입력

기존 엔진의 shlex.split으로 명령과 인자를 분리한다. SET a "hello world"는 값 하나로 처리된다. 명령 대소문자는 엔진에서 정규화한다. 사용자 입력을 운영체제 명령으로 실행하거나 eval에 전달하지 않는다. 공백만 있는 줄은 REPL에서 무시하는 설계다. 문자열 출력은 JSON 문자열 표현을 이용해 따옴표·특수문자를 표시한다.

## 9.3 잘못된 명령·인자·정수·OOM 오류

| 유형 | 공식 출력 형식 |
|---|---|
| 알 수 없는 명령 | (error) ERR unknown command 'BOGUS' |
| 인자 수 오류 | (error) ERR wrong number of arguments for 'GET' command |
| 정수 오류 | (error) ERR value is not an integer or out of range |
| OOM(메모리 한도 초과) | (error) OOM command not allowed when used_memory > 'maxmemory' |

잘못된 따옴표는 이 예제에서 (error) ERR invalid quoting을 반환한다. 기대되는 입력 오류는 엔진 결과로 표시하여 반복 입력을 유지한다. 예상하지 못한 내부 프로그램 오류까지 무조건 성공/계속 처리하지 않는다. OOM은 논리적 메모리 한도 오류이며 실제 OS 메모리 고갈 시험이 아니다.

**재현 입력과 오류(E05):** 빈 저장소에서 HELLO(알 수 없는 명령), GET(인자 수), CONFIG SET maxmemory abc(정수), CONFIG SET maxmemory 1 이후 SET aa x(OOM)를 순서대로 입력한다. 위 표와 동일한 네 유형(첫 줄은 명령명 HELLO)이 출력되며 DBSIZE는 (integer) 0이다. 추가로 닫히지 않은 따옴표 SET a "x는 (error) ERR invalid quoting이다. [실제 캡처](../evidence/captures/cli-errors.txt).

## 9.4 exit/quit 및 반복 실행 안정성

exit/quit은 공식 종료 명령이다. 앞뒤 공백과 대소문자를 정규화하여 처리한다. EOF(입력 끝)와 Ctrl+C(사용자 중단)는 추가 종료 방법이다. 단위 시험의 reader와 writer는 실제 입력/출력을 대체하여 프롬프트, 세션 상태 및 명령 반환을 검증한다. 새 세션은 메모리 데이터를 다시 초기화한다. 네트워크, 영속성, 복잡 자료형, 동시성은 공식 범위 밖이다. 최종 통합/성능 및 최소 Python 3.8 버전 검증은 다음 단계에서 수행한다.

## 평가 연결

[B5-1-E01](../evaluation/EVALUATION_GUIDE.md#b5-1-e01) · [B5-1-E05](../evaluation/EVALUATION_GUIDE.md#b5-1-e05). [추적표](../evaluation/traceability.md) 유지.

## 이해 확인

1. 왜 엔진을 반복마다 생성하지 않는가? — 한 세션의 키 상태를 유지하기 위해서다.
2. 따옴표 오류 후 다음 명령은? — 기존 상태를 유지한 채 입력을 다시 받는다.
3. 실제 OOM을 유발하는가? — 아니다. 논리적 한도 오류를 반환한다.
4. 종료 후 데이터가 남는가? — 메모리 전용이므로 다음 세션에는 남지 않는다.

## 다음 장

제10장. 통합 실습과 기능·성능 검증.
