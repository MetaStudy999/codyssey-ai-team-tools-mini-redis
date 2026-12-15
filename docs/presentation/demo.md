# B5-1 CLI 시연 절차

이 원고의 확인 값은 최신 실제 제품 CLI 캡처와 시험을 기준으로 한다. [정상 실행 원본](../evidence/captures/cli-functional.txt) · [화면](../../assets/screenshots/cli-functional.png) · [오류 화면](../../assets/screenshots/cli-errors.png). 발표자가 직접 수행한 결과는 리허설 체크리스트에 기록한다. [발표 대본](script.md) · [시험 기록](../progress.md#단계-07-시험과-측정)

## 시연 시작

저장소 루트에서 새 Mini Redis 프로세스를 연다. 프롬프트 `mini-redis>`가 뜨면 아래 CLI 입력만 한 줄씩 붙여 넣는다.

```bash
python3 --version
python3 -B -X utf8 main.py
```

## 필수 명령 10종 시연

기존 `test_cli_all_commands_share_state`에서 실제 자식 CLI의 표준 출력이 아래 확인 값과 일치했다. 실습 중에는 오른쪽 열과 터미널 값을 대조한다. [시나리오 소스](../../tests/runtime/test_runtime.py) · [당시 결과](../progress.md#단계-07-시험과-측정)

| 순서 | CLI 입력 | 확인할 값 |
|---:|---|---|
| 1 | `CONFIG SET maxmemory 10` | `OK` |
| 2 | `SET a "한 글"` | `OK`. 키 1바이트에 값 7바이트 |
| 3 | `SET b x` | `OK`. 두 엔트리 합계 10바이트 |
| 4 | `EXPIRE b 3600` | `(integer) 1` |
| 5 | `GET a` | `"한 글"`. a가 최근 사용 목록의 머리로 이동 |
| 6 | `SET c y` | `OK`. 한도 초과로 b를 자동 제거 |
| 7 | `TTL b` | `(integer) -2` |
| 8 | `EXISTS b` | `(integer) 0` |
| 9 | `DBSIZE` | `(integer) 2` |
| 10 | `INFO memory` | `used_memory:10`, `maxmemory:10`, `evicted_keys:1` |
| 11 | `DEL a` | `(integer) 1` |
| 12 | `KEYS` | `"c"` |
| 13 | `EXPIRE c 3600` | `(integer) 1` |
| 14 | `SET c z` | `OK` |
| 15 | `TTL c` | `(integer) -1`. 덮어쓰기로 기한 초기화 |
| 16 | `INFO memory` | `used_memory:2`, `maxmemory:10`, `evicted_keys:1` |

본 시연만 할 때는 `quit`으로 끝낸다. 아래 실시간 만료까지 보여 줄 때는 현재 제품 프로세스에서 계속 입력한다.

## 실제 시간 만료 확인

1. `EXPIRE c 1`의 `(integer) 1`을 확인한 뒤 1초 이상 기다린다.
2. `GET c`의 `(nil)`과 `TTL c`의 `(integer) -2`를 확인한다.
3. `INFO memory`에서 사용량은 0, 한도는 10, 누적 제거 수는 1이다.
4. `quit`을 입력해 제품 프로세스를 종료한다.

이 연장 시연의 판단 기준은 명령 규칙에 따랐다. 직전 검증의 별도 `test_cli_real_time_expiry`는 1초가 지난 키의 GET·TTL·메모리 차감을 실제 자식 CLI에서 확인했다. [실시간 만료 시험](../../tests/runtime/test_runtime.py) · [검증 기록](../progress.md#시험-명령과-결과)

## 표준 오류 확인

오류 형식을 보여 줄 때는 별도의 새 제품 프로세스에서 `HELLO`, `GET`, `CONFIG SET maxmemory abc`를 입력한다. 이어 `CONFIG SET maxmemory 1`, `SET aa x`로 단일 엔트리 OOM을 확인한다. `DBSIZE`로 다음 명령에 응답하는지 확인하고 `quit`으로 끝낸다. [실제 오류 출력 기록](../progress.md#실제-cli-입출력)

## 시연 장애 시 보여 줄 기록

아래 세 줄은 기존 30바이트 예시를 실제로 실행해 저장한 로그에서 발췌했다. 이 로그의 한도와 위 시연의 한도가 다르다.

```text
used_memory:22
maxmemory:30
evicted_keys:1
```

현재 입력과 처음 달라진 응답을 남긴다. 제품 프롬프트가 살아 있으면 `quit`으로 돌아온 뒤 새 제품 프로세스에서 순서를 되짚을 수 있다. 발표 시간에는 아래 기록으로 전환한다. [30바이트 입력·오류 로그](../progress.md#실제-cli-입출력) · [10바이트 전체 세션 검증과 두 Python 버전 결과](../progress.md#단계-07-시험과-측정)
