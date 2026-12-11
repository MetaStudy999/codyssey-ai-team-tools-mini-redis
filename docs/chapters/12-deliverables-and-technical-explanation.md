# B5-1 제12장. 결과물 정리와 기술 설명

> 교안 V1.0 · 공식 원문 및 앞 장의 독립 시험 기반. 기존 회귀 시험 37/37 PASS 및 1만/10만 건 실측. 실제 평가 NOT_VERIFIED.

[미션 원문](../mission.md) · [실습](../labs/12-deliverables-and-technical-explanation.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 학습 목표

- 필수 제출물을 정리하고 실제 근거와 재현 조건을 확인한다.
- 기존 독립 시험과 실제 환경의 차이를 설명한다.
- 기술 선택, 한계 및 후속 검증 범위를 명확히 구분한다.

## 12.1 CLI 프로그램과 실행·사용 방법 정리

원문 2의 결과물은 필수 명령 10종이 정상 동작하는 CLI 프로그램 하나다. CLI(Command Line Interface, 명령줄 인터페이스)의 반복 실행(REPL)을 제9~10장의 main.py와 여섯 엔진/자료구조 모듈로 구성한다. Python 3.8 이상이 공식 하한이다. 이번 시험은 Python 3.13.5에서 수행했으며 3.8 실제 호환은 미검증이다. 코드 블록에서 파일을 생성한 뒤 python3 main.py로 실행한다. 이번 작업은 교안 및 실습 문서만 반영하므로 저장소 루트에 최종 제출용 main.py를 별도 배치하지 않는다.

| 기능 | 명령 |
|---|---|
| 기본 | SET, GET, DEL, EXISTS, DBSIZE, KEYS |
| 메모리 | CONFIG SET maxmemory, INFO memory |
| 만료 | EXPIRE, TTL |

정상·오류 출력과 exit/quit을 제9장과 동일하게 설명한다. 네트워크·영속성은 요구하지 않는다.

## 12.2 자료구조 선택 근거·시간복잡도·검증 결과

| 구성 | 핵심 성질 |
|---|---|
| 직접 해시맵 | 체이닝 충돌 해결, 부하율 0.75 초과 2배 확장. 평균 조회 O(1) 가정, 최악 체인 O(n) |
| 이중 연결 리스트(DLL) | 노드 참조가 있을 때 이동·삭제 O(1) |
| 최소 힙 | peek O(1), pop/push 이동 O(log n), 확장 복사 별도 |
| 저장 엔진 | 키→노드 참조, LRU·TTL·메모리 상태 조정 |

키 해시 비용은 문자열 길이에 비례하고 만료/자동 제거가 여러 개면 추가 비용이 발생한다. 제6~10장의 논리적 만료 무효화는 오래된 힙 항목이 남는 지연 삭제 방식이다. 원문의 DEL 시 TTL 관련 구조 제거가 물리적 즉시 삭제를 뜻하는지 평가자와 확인하고, 엄격한 즉시 제거 요구라면 indexed heap 등 별도 개선이 필요하다. 실제 독립 재시험은 통합 6건, REPL 10건, TTL 11건, 메모리 10건, 합계 37건 통과했다. 기존 통합 시험의 금지 자료형 검사는 대표 AST 패턴이며 전수 우회 탐지는 아니다.

## 12.3 LFU·10만 건 확장·메모리 오버헤드 모델 비교

LRU(Least Recently Used, 가장 오래 미사용한 키 제거)와 LFU(Least Frequently Used, 가장 적게 사용한 키 제거)는 기준이 다르다. LFU는 빈도 카운터 및 빈도별 노드 목록, 동률 기준과 최소 빈도 추적이 필요하다. 이번에 LFU는 구현하지 않았다.

실제 격리 Linux Python 3.13.5에서 각각 별도 프로세스로 동일 패턴의 SET/GET을 수행했다.

| 키 수 | SET 전체 초 | GET 전체 초 | 논리 바이트 | 프로세스 최대 RSS(KiB) |
|---:|---:|---:|---:|---:|
| 10,000 | 0.201 | 0.164 | 58,890 | 98,572 |
| 100,000 | 1.865 | 1.812 | 688,890 | 129,168 |

RSS(Resident Set Size, 물리 메모리 상주 크기)는 프로세스의 최대 상주량이며 Python 런타임, 객체, 할당자 및 환경의 영향을 포함한다. ru_maxrss는 Linux에서 KiB 단위이며 실제 엔트리 오버헤드만 분리한 값이 아니다. 논리 바이트는 공식 키·값 UTF-8 합계이며 서로 다른 목적의 모델이다. 이번 실측은 각 크기 1회, 고정 키 분포·TTL 없음·한도 없음 조건이다. 다양한 충돌, 만료 폭주, 실제 동시 부하는 미측정이다. 10배 증가 시 힙 잔여 항목과 재해싱, 객체 수 등을 별도 프로파일링할 수 있다.

## 12.4 실제 구현과 확장 제안의 한계 구분

필수 엔진·REPL과 제11장 동적 배열/BST/Pub/Sub 선택 예제를 분리한다. 보너스는 기존 필수 프로그램에 연결하지 않았다. 최종 제출은 실행 코드, 실행 안내, 실제 테스트 로그, 자료구조 설명 및 알려진 한계를 포함한다. 실제 사용자 숙달과 최소 버전 시험, 최종 제출 및 평가 인수는 미검증이다. 제1~12장 교안과 실습 문서의 작성은 완료되지만 제품 배치 및 공식 평가를 완료했다고 주장하지 않는다.

## 평가 연결

[B5-1-E01](../evaluation/EVALUATION_GUIDE.md#b5-1-e01) · [B5-1-E06](../evaluation/EVALUATION_GUIDE.md#b5-1-e06) · [B5-1-E07](../evaluation/EVALUATION_GUIDE.md#b5-1-e07) · [B5-1-E08](../evaluation/EVALUATION_GUIDE.md#b5-1-e08) · [B5-1-E09](../evaluation/EVALUATION_GUIDE.md#b5-1-e09) · [B5-1-E10](../evaluation/EVALUATION_GUIDE.md#b5-1-e10) · [B5-1-E11](../evaluation/EVALUATION_GUIDE.md#b5-1-e11) · [B5-1-E12](../evaluation/EVALUATION_GUIDE.md#b5-1-e12) · [B5-1-E13](../evaluation/EVALUATION_GUIDE.md#b5-1-e13) · [B5-1-E14](../evaluation/EVALUATION_GUIDE.md#b5-1-e14) · [B5-1-E15](../evaluation/EVALUATION_GUIDE.md#b5-1-e15) · [B5-1-E16](../evaluation/EVALUATION_GUIDE.md#b5-1-e16) · [B5-1-E17](../evaluation/EVALUATION_GUIDE.md#b5-1-e17). 기존 [추적표](../evaluation/traceability.md)의 공식 문항과 검증 상태는 유지한다. 이 장은 앞 장의 설명 및 근거를 정리하며 새 평가항목을 만들지 않는다.

## 이해 확인

1. 독립 시험 PASS가 실제 평가 PASS인가? — 아니다. 실제 환경과 사용자 재현이 필요하다.
2. 증거가 없으면? — 미검증으로 표시하고 실제 출력 확보 후 갱신한다.
3. 교안 종료 후에는? — 실제 검증·근거 확보 단계이며 새 장은 작성하지 않는다.
