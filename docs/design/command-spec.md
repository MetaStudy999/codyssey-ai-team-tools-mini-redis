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

유효한 키 명령 전 만료 정리가 일어날 수 있다. 입력 해석은 shlex.split으로 공백·따옴표를 처리하고 오류는 기존 ERR/OOM 결과 문자열을 보존한다. CLI의 exit/quit/EOF/Ctrl+C는 명령 10종과 별도의 종료 처리이다. [공식 원문](../mission.md) · [CLI 실제 시험](../../tests/runtime/test_runtime.py).
