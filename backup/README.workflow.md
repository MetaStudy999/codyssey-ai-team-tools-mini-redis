# codyssey-ai-team-tools-mini-redis

> 공통 운영 지침 V1.0.0 적용. 기존 파일 전체는 [backup/](backup/)에 원본 그대로 보관했습니다. 기존 학습 목차와 순서를 유지합니다. 기존 교안의 새 기준 검증은 별도 수행합니다.

- [AGENTS.md](AGENTS.md) · [미션 정보](docs/mission.md) · [진행 상태](docs/progress.md) · [기존 README](backup/README.md)
- [기존 AGENTS.md](backup/AGENTS.md)는 보관용이며 현재 지침은 최상위 AGENTS.md입니다.
- 보관된 기존 실습의 파일 경로는 backup/ 기준으로 확인하세요.


## 파트 1. 미션 5-1 따라하기 목차

### 제1장. [미션 소개 및 Mini Redis 이해](backup/docs/B5-1-CHAPTER-01.md)

- 1.1 미션 목표와 최종 결과물
- 1.2 Redis와 인메모리 키-값 저장소의 원리
- 1.3 해시맵·이중 연결 리스트·최소 힙의 역할
- 1.4 필수 구현 범위와 제약사항

### 제2장. [개발 환경 및 프로젝트 준비](backup/docs/B5-1-CHAPTER-02.md)

- 2.1 Ubuntu 및 Python 3.8 이상 환경 확인
- 2.2 GitHub 저장소와 프로젝트 폴더 준비
- 2.3 자료구조별 독립 모듈 및 파일 구성

### 제3장. 이중 연결 리스트(Doubly Linked List) 구현

- 3.1 노드와 prev·next·data 구조 설계
- 3.2 insert\_front·insert\_back 구현
- 3.3 remove\_front·remove\_back·remove\_node 구현
- 3.4 move\_to\_front 및 O(1) 연산 이해

### 제4장. 해시맵(Hash Map) 구현

- 4.1 키-값 저장 구조 및 해시 함수 직접 설계
- 4.2 버킷과 체이닝 방식의 충돌 해결
- 4.3 put·get·remove·contains·keys·size 구현
- 4.4 부하율 0.75 초과 시 버킷 2배 확장

### 제5장. 최소 힙(Min Heap) 구현

- 5.1 배열 기반 최소 힙 구조 설계
- 5.2 push·pop·peek·size 구현
- 5.3 heapify\_up·heapify\_down 구현
- 5.4 만료 시각과 키를 저장하는 구조 구현

### 제6장. Mini Redis 저장 엔진 및 기본 명령어 구현

- 6.1 SET·GET 데이터 저장 및 조회
- 6.2 DEL·EXISTS 삭제 및 존재 확인
- 6.3 DBSIZE·KEYS 전체 개수 및 목록 조회
- 6.4 Redis 형식의 결과 출력

### 제7장. 메모리 관리 및 LRU 구현

- 7.1 해시맵과 이중 연결 리스트를 연결한 사용 순서 추적
- 7.2 UTF-8 기준 used\_memory 계산
- 7.3 CONFIG SET maxmemory 및 INFO memory 구현
- 7.4 LRU 자동 제거 및 evicted\_keys 누적 관리
- 7.5 최대 메모리 무제한 설정과 OOM 처리

### 제8장. TTL 만료 시간 관리 구현

- 8.1 EXPIRE 명령어와 만료 시각 설정
- 8.2 TTL 명령어와 남은 시간 반환
- 8.3 최소 힙 기반 만료 데이터 처리
- 8.4 SET 덮어쓰기 시 TTL 초기화
- 8.5 DEL 및 만료 시 데이터·LRU·TTL 구조 정리

### 제9장. CLI 명령줄 인터페이스 구현

- 9.1 mini-redis 프롬프트와 REPL 반복 실행
- 9.2 명령어 및 인자 파싱
- 9.3 문자열과 따옴표 입력 처리
- 9.4 잘못된 명령·인자 개수·정수 형식 오류 처리
- 9.5 exit·quit 종료 명령 구현

### 제10장. 전체 기능 통합 및 실행 따라하기

- 10.1 자료구조와 저장 엔진, CLI 연결
- 10.2 데이터 저장·조회·삭제 실습
- 10.3 메모리 제한 및 LRU 제거 실습
- 10.4 TTL 설정 및 만료 실습
- 10.5 오류 처리 실습 및 README 실행 방법 정리
