# 필수 명령어 명세

| 명령어 | 입력 | 정상/조건별 반환 | 상태 변경 |
|---|---|---|---|
| SET | key value | OK 또는 OOM | 값 저장, 기존 TTL 초기화, LRU 갱신 |
| GET | key | "value" 또는 (nil) | 성공 시 LRU 갱신 |
| DEL | key | (integer) 1/0 | 저장·LRU 제거, TTL 무효화 |
| EXISTS | key | (integer) 1/0 | 없음 |
| DBSIZE | 없음 | (integer) N | 없음 |
| KEYS | 없음 | 인용 키 목록 또는 (empty array) | 없음 |
| CONFIG SET maxmemory | 0 이상 정수 바이트 | OK | 한도 갱신, 필요한 LRU 제거 |
| INFO memory | 없음 | used_memory/maxmemory/evicted_keys | 없음 |
| EXPIRE | key seconds | (integer) 1/0 | 만료 설정 또는 즉시 삭제 |
| TTL | key | (integer) -2/-1/N | 없음 |

표의 상태 변경 “없음”은 명령의 직접 효과이다. 유효한 명령 실행 전 만료 정리가 일어날 수 있어 키·힙·LRU와 메모리 사용량은 달라질 수 있다. 입력 해석은 shlex.split으로 공백·따옴표를 처리하고 오류는 기존 ERR/OOM 결과 문자열을 보존한다. CLI의 exit/quit/EOF/Ctrl+C는 명령 10종과 별도의 종료 처리이다. [공식 원문](../mission.md) · [CLI 실제 시험](../../tests/runtime/test_runtime.py).

## INFO memory 필드 순서

엔진 반환 문자열의 순서는 used_memory, maxmemory, evicted_keys이며 줄마다 개행 LF로 구분한다. 값은 단위 없는 십진 정수이다. 마지막 줄 뒤 엔진 반환 문자열에는 추가 개행이 없고 CLI print가 개행을 붙인다. 공식 30바이트 시연 예:

```text
used_memory:22
maxmemory:30
evicted_keys:1
```

[정확한 문자열 검증](../../tests/unit/test_memory_engine.py) · [실제 출력](../evidence/captures/cli-functional.txt)

## 표준 오류 비교

| 입력 (새 세션 순서) | 출력 | 분류 |
|---|---|---|
| HELLO | `(error) ERR unknown command 'HELLO'` | 명령 오류 |
| GET | `(error) ERR wrong number of arguments for 'GET' command` | 인자 오류 |
| CONFIG SET maxmemory abc | `(error) ERR value is not an integer or out of range` | 정수 오류 |
| CONFIG SET maxmemory 1 후 SET aa x | `(error) OOM command not allowed when used_memory > 'maxmemory'` | 메모리 부족 |

이후 DBSIZE가 (integer) 0으로 정상 응답했다. [실제 오류 원본](../evidence/captures/cli-errors.txt). 단일 엔트리 거부는 이미 유효한 기존 값을 덮어쓰지 않으며, 명령 경로의 만료 정리는 별도로 일어날 수 있다.
