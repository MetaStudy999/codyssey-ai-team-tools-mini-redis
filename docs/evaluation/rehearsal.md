# B5-1 모의 평가 계획

정답을 먼저 제시하지 않는다. 사용자 직접 답변·시연 및 추가 질문, 실제 독립 평가 역할 유무를 기록한다. 10~30초 핵심, 1~3분 상세, 30초 재현 시작은 훈련 목표. 실제 수행·점수 없음.

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 사전 설계 DRAFTED, 실제 시험 NOT_VERIFIED.

- B5-1-E01: String 타입 기본 동작: SET, GET, DEL, EXISTS, DBSIZE, KEYS 명령어가 모두 정상 동작하는가? — 추가: EXISTS와 GET의 차이? — [reproduction](reproduction.md#b5-1-e01) — 미실시
- B5-1-E02: LRU 자동 제거: maxmemory 설정 후 제한 초과 시 가장 오래된 키가 자동 제거되는가? — 추가: GET user:1을 제거 전에 호출하면? — [reproduction](reproduction.md#b5-1-e02) — 미실시
- B5-1-E03: 메모리 정보 확인: INFO memory에서 used_memory/maxmemory/evicted_keys가 규칙에 맞게 출력되는가? — 추가: 문자 수와 바이트 수는? — [reproduction](reproduction.md#b5-1-e03) — 미실시
- B5-1-E04: TTL 관리: EXPIRE/TTL 규칙이 동작하며 만료된 키가 적절히 제거되는가? — 추가: SET 덮어쓰면? — [reproduction](reproduction.md#b5-1-e04) — 미실시
- B5-1-E05: 에러 처리: 잘못된 명령/인자/정수 오류/OOM이 표준 형식으로 출력되는가? — 추가: OOM 오류 후 기존 데이터는? — [reproduction](reproduction.md#b5-1-e05) — 미실시
- B5-1-E06: 이중 연결 리스트의 노드 구조(prev, next, data)와 핵심 메서드들이 O(1)로 동작하도록 어떻게 구성했는지 설명할 수 있는가? — 추가: 값만 아는 노드를 삭제할 때도 O(1)? — [reproduction](reproduction.md#b5-1-e06) — 미실시
- B5-1-E07: 해시맵에서 직접 설계한 해시 함수가 어떤 입력을 받아 어떤 과정을 거쳐 인덱스를 만드는지 설명할 수 있는가? — 추가: 좋은 해시 함수 기준? — [reproduction](reproduction.md#b5-1-e07) — 미실시
- B5-1-E08: 충돌 해결을 체이닝 방식으로 어떻게 구현했는지(버킷 내부 구조 선택 포함) 설명할 수 있는가? — 추가: 충돌을 없앨 수 있나? — [reproduction](reproduction.md#b5-1-e08) — 미실시
- B5-1-E09: 로드 팩터 0.75 초과 시 “버킷 2배 확장”을 어떤 절차로 수행하는지 설명할 수 있는가? — 추가: 리사이즈 비용은? — [reproduction](reproduction.md#b5-1-e09) — 미실시
- B5-1-E10: LRU 구현에서 “해시맵 + 이중 연결 리스트”가 각각 어떤 역할을 하고, 왜 둘 다 필요한지 설명할 수 있는가? — 추가: 리스트만 쓰면? — [reproduction](reproduction.md#b5-1-e10) — 미실시
- B5-1-E11: O(1) LRU 달성 원리를 “조회(해시) + 갱신(리스트 이동)” 관점에서 설명할 수 있는가? — 추가: 항상 O(1)? — [reproduction](reproduction.md#b5-1-e11) — 미실시
- B5-1-E12: TTL 관리에 힙을 사용한 이유(가장 빠른 만료를 빠르게 찾는 성질)를 설명할 수 있는가? — 추가: 왜 정렬 리스트가 아닌가? — [reproduction](reproduction.md#b5-1-e12) — 미실시
- B5-1-E13: 메모리 초과 시 eviction 흐름을 단계별로 설명할 수 있는가? (used_memory 산정/갱신, LRU 제거, evicted_keys 증가 포함) — 추가: TTL 만료도 evicted_keys에 포함되나? — [reproduction](reproduction.md#b5-1-e13) — 미실시
- B5-1-E14: GET 명령어 전체 흐름을 순서대로 설명할 수 있는가? (TTL 확인→삭제 여부→값 반환→LRU 갱신 조건) — 추가: 만료 키를 이동하면? — [reproduction](reproduction.md#b5-1-e14) — 미실시
- B5-1-E15: “만약 LRU 대신 LFU정책을 구현한다면 자료구조를 어떻게 변경해야 하는가?”에 합리적으로 답변할 수 있는가? — 추가: 오래된 인기 데이터는? — [reproduction](reproduction.md#b5-1-e15) — 미실시
- B5-1-E16: “데이터가 10만 건으로 늘어나면 현재 구조에서 병목이 될 수 있는 부분은 어디이며, 어떻게 개선할 수 있는가?”에 답변할 수 있는가? — 추가: 평균만 보고 충분한가? — [reproduction](reproduction.md#b5-1-e16) — 미실시
- B5-1-E17: “used_memory에 자료구조 오버헤드까지 포함하는 모델로 바꾸면 무엇이 달라지고, 공정한 비교/채점을 위해 어떤 보정이 필요할지” 설명할 수 있는가? — 추가: 실제 프로세스 RSS와 같나? — [reproduction](reproduction.md#b5-1-e17) — 미실시
