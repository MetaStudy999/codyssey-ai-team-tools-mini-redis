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
| 06 장별 실습 및 개발 | IN_PROGRESS | 실습 문서 12/12 작성 완료; 기존 회귀 시험 37/37 PASS 및 1만/10만 건 실측; 실제 인수 NOT_VERIFIED |
| 07 실제 검증 및 근거 확보 | NOT_VERIFIED | 시험 0건 |
| 08 평가 대응 자료 최종 완성 | IN_PROGRESS | DRAFTED 17/17, 실제 증거·시연 미확인 |
| 09 발표 및 포트폴리오 제작 | TODO | 미작성 |
| 10 독립 모의 평가 및 최종 인수 | TODO | 사용자 수행 미실시 |

## 문서 표준화
초기 표준화 6종 반영 후 사용자 요청에 따라 AGENTS/README_TEMPLATE/README/mission-profile/progress 5종 갱신. 추적표·공식 원문·백업 유지. 실제 구현·실습·배포는 범위 밖. 다음 작업은 승인된 장 또는 요청 범위만 수행한다.

## 이전 이력
[표준화 전 진행 기록](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/blob/2f9cda7e504e6b47caf29de493b54cb860179946/docs/progress.md). [기존 자료](../backup/).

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
