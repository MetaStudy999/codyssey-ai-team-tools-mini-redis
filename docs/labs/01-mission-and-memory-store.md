# B5-1 제1장 실습. 미션 이해와 메모리 저장소의 원리

> 실습 V1.1 · 초판 개념 예시. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[제1장 교안](../chapters/01-mission-and-memory-store.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**실습 목표:** Mini Redis의 필수 명령 10종과 구현 범위를 설명한다. 해시맵·이중 연결 리스트·최소 힙의 역할을 구분한다. LRU·TTL·메모리 제한의 차이를 예제 값으로 설명한다.

**준비:** Linux Bash, Git, Python 3.8 이상(버전 확인; 설치는 후속 장). 예상 소요 20~35분(학습자에 따라 다름). 운영 서비스 변경이나 패키지 설치는 하지 않는다.

## 실습 1.1 — 요구사항과 Python 환경 확인

**실행 위치:** 미션 저장소 최상위. Linux Bash 터미널. 읽기 전용 점검이며 설치하지 않는다.

```bash
pwd
git rev-parse --short HEAD
python3 --version
test -f docs/mission.md && echo "mission: present"
test -f docs/evaluation/criteria.md && echo "criteria: present"
```

pwd는 현재 폴더, git rev-parse는 현재 커밋, python3 --version은 실제 설치 버전을 표시한다. Python 3.8 이상인지 확인한다. test -f는 파일 존재 여부만 확인한다.

## 실습 1.2 — UTF-8 메모리 계산 재현

다음은 미션의 메모리 산정 공식을 별도로 체험하는 교육 예제다. dict/set/collections를 사용하지 않는다. 실제 저장 엔진은 아직 구현하지 않는다.

```bash
python3 - <<'PY'
entries = [('user:1', 'Alice'), ('user:2', 'Bob'), ('user:3', 'Charlie')]
sizes = []
for key, value in entries:
    size = len(key.encode('utf-8')) + len(value.encode('utf-8'))
    sizes.append(size)
    print(key, size)
print('total:', sum(sizes))
print('after LRU example:', sum(sizes[1:]))
print('Korean example:', len('한'.encode('utf-8')) + len('값'.encode('utf-8')))
PY
```

- python3 -는 표준 입력에서 코드를 읽는다. <<'PY'는 아래 코드 블록을 그대로 전달한다.
- encode('utf-8')는 문자열을 바이트로 바꾸고 len은 길이를 센다. sum은 수치 합계를 계산한다.
- 예상 출력: user:1 11, user:2 9, user:3 13, total: 33, after LRU example: 22, Korean example: 6.
- 위 계산은 배열에 적은 예제이며 실제 LRU 구현/시험이 아니다.

## 실습 1.3 — LRU와 TTL을 손으로 비교

다음 표의 명령은 미래 Mini Redis CLI의 입력 예시다. 현재 Bash 명령으로 실행하지 않는다.

| 순서 | 가상 입력/조건 | 기대 설명 |
|---|---|---|
| 1 | SET a x, SET b y | 최근 사용 키 b, 오래된 키 a |
| 2 | GET a | 최근 사용 키 a |
| 3 | 메모리 한도 초과 | 다른 조건 동일 시 b가 먼저 제거 후보 |
| 4 | EXPIRE a 3 | a의 만료 설정 |
| 5 | 3초 이상 경과 후 GET a | (nil); LRU 갱신 없음 |

두 정책이 다르게 작동하는 이유를 설명한다. TTL은 시간 기준이고 LRU는 사용 순서 기준이다. 실제 시간 측정과 저장 엔진 동작은 후속 장에서 검증한다.

### 오류 대응

- python3 명령이 없거나 버전이 부족하면 기록하고 제2장의 환경 구축으로 넘어갈 때 설치 방법을 확인한다.
- 예상 바이트 수와 다르면 입력 문자열과 UTF-8 인코딩을 확인한다.
- CLI가 아직 없다면 예시 명령을 실제로 실행한 것처럼 기록하지 않는다.

## 실습 완료 체크리스트

- [ ] 공식 미션과 필수 결과물을 읽고 설명했다.
- [ ] 예제 실행 또는 관측을 직접 수행했다.
- [ ] 예상 결과와 실제 결과를 구분하여 기록했다.
- [ ] 관련 평가 질의에 답변하고 부족한 개념을 표시했다.

## 실제 수행 기록 (사용자 작성)

| 항목 | 값 |
|---|---|
| 날짜·시간 / 환경 / Git 커밋 | 미기록 |
| 실제 명령과 출력 | 미실행 |
| 예상과 일치 여부 | NOT_VERIFIED |
| 개인 이해도·재현 여부 | 미확인 |

가상 예제는 SIMULATED 또는 REFERENCE로 표시하고, 실제 미션 증거는 후속 장에서 확보한다.
