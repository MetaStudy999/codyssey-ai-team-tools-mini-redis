# 데이터 정합성 규칙

명령이 성공하거나 오류로 끝난 뒤 내부 구조가 모순되지 않아야 한다.

| 규칙 | 검사 |
|---|---|
| 유효한 키 집합과 LRU 노드 집합 일치 | 중복 없음, 각 엔트리의 node 참조·소유권, prev/next 연결, head/tail |
| 항목 개수 일치 | 해시 size = LRU size = 실제 노드 수 |
| 메모리 일치 | used_memory = 모든 유효 키/값의 UTF-8 크기 합계 |
| 한도 일치 | maxmemory가 양수라면 정상 처리 후 used_memory 이하 한도 충족 |
| 최소 힙 순서 | 각 부모 원소가 자식보다 작거나 같음 |
| TTL 일치 | 유효 만료 시각의 힙 쌍이 존재하고 무효 기록은 현재 엔트리를 지우지 않음 |
| OOM 안전성 | 거부된 덮어쓰기가 기존 값·TTL을 훼손하지 않음 |
| 제거 수 | TTL 만료/명시적 삭제는 LRU evicted_keys 증가로 계산하지 않음 |

검증 코드는 [test_invariants.py](../../tests/integration/test_invariants.py) 및 [기존 통합 시험](../../tests/integration/test_integration.py)에 있다. 테스트에서만 비교용 내장 집합을 사용하며 제품에서는 제한 자료형을 쓰지 않는다. 지연 삭제는 힙에 일시적으로 무효 기록을 보관하는 정책이므로 해시 키 개수와 힙 원소 개수가 항상 같아야 한다고 가정하지 않는다.
