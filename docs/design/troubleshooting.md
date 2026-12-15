# 장애 및 문제 해결

| 증상 | 원인 확인 | 조치·검증 |
|---|---|---|
| ModuleNotFoundError | 현재 경로, repo 루트 여부 확인 | 루트에서 python3 -B main.py; 기존 import 호환 경로 사용 |
| CI Python 3.8 설치 실패 | 최신 Ubuntu 실행기에는 3.8 배포본이 없을 수 있음 | Python 3.8은 Ubuntu 22.04 실행기로 고정하고 실제 CI 결과 확인 |
| 시험이 0개 | 테스트 시작 폴더와 패키지 초기화 확인 | 루트에서 python3 -B -m unittest discover -s tests -v |
| OOM 출력 | INFO memory와 단일 key/value 바이트 확인 | 정상 제한 거부인지 확인; 불필요한 데이터 제거 또는 한도 정책 변경 |
| TTL이 -1 또는 -2 | 만료 미설정/키 없음/만료 여부 구분 | EXPIRE·TTL 흐름에 따라 재현 |
| 매우 큰 TTL 값 오류 | 실수 연산 정밀도 확인 | 정수 나노초 구현과 최대 정수 경계 시험 확인 |
| 힙 수가 키 수보다 많음 | EXPIRE 반복 후 지연 삭제 여부 확인 | 가상 시계로 기한 도달 후 정리와 값 보존 시험; 즉시 메모리 압축으로 오인하지 않음 |
| 성능 수치 차이 | Python 버전·OS·입력 크기·RSS 측정 조건 확인 | 동일 조건 재측정, Linux 최대 RSS와 논리 바이트 구분 |

[실제 검증과 재현 명령](../evidence/verification.md) · [평가 재현](../evaluation/reproduction.md).
