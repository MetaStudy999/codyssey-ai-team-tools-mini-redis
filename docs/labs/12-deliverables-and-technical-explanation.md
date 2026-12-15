# B5-1 제12장 실습. 결과물 정리와 기술 설명

> 실습 V1.1 · 초판 회귀 37/37 PASS 및 1만/10만 건 실측. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/12-deliverables-and-technical-explanation.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 12.1 — 실행 코드 준비

새 임시 폴더에서 [제10장 실습](10-integration-and-performance.md)의 일곱 제품 모듈과 test_integration.py를 그대로 준비한다. 제9장 test_repl.py, 제8장 test_ttl_engine.py, 제7장 test_memory_engine.py도 해당 실습에서 같은 폴더에 작성한다. 이전 파일을 덮어쓰지 않는다.

```bash
python3 --version
python3 main.py
```

공식 예제의 30바이트 한도와 user:1 Alice, user:2 Bob, user:3 Charlie를 순서대로 저장한다. 기대: user:1 제거, INFO memory 22/30/1. EXPIRE/TTL의 실제 시간 경계는 가상 시계 시험과 구분한다.

## 실습 12.2 — 기존 회귀 시험

```bash
python3 -m unittest -v test_integration test_repl test_ttl_engine test_memory_engine
sha256sum *.py
```

2026-12-12, Python 3.13.5 실제 재시험: 37/37 PASS(6+10+11+10). 제품 모듈 7개 및 시험 파일은 제7~10장의 지문과 동일한 이전 시험 파일을 복사하여 사용했다. 초판 독립 예제에 대한 사용자 환경 및 최소 버전은 미검증. 현행 제품 Python 3.8/3.12 각각 80/80 PASS.

## 실습 12.3 — 1만/10만 건 별도 프로세스 측정

```bash
cat > benchmark_final.py <<'PY'
import resource
import sys
from time import perf_counter
from ttl_engine import TTLEngine

n = int(sys.argv[1])
if n not in (10000,100000):
    raise ValueError('choose 10000 or 100000')
engine = TTLEngine()
start = perf_counter()
for i in range(n):
    assert engine.execute(f'SET k{i} x') == 'OK'
set_seconds = perf_counter()-start
start = perf_counter()
for i in range(n):
    assert engine.execute(f'GET k{i}') == '"x"'
get_seconds = perf_counter()-start
assert engine.data.size() == n
print(f'n={n} set_s={set_seconds:.3f} get_s={get_seconds:.3f} logical_bytes={engine.used_memory} peak_rss_kib={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}')
PY
python3 benchmark_final.py 10000
python3 benchmark_final.py 100000
sha256sum benchmark_final.py
```

Linux 전용 resource.ru_maxrss는 최대 RSS이며 현재 사용량이 아니다. 실제 실행 결과:

```text
n=10000 set_s=0.201 get_s=0.164 logical_bytes=58890 peak_rss_kib=98572
n=100000 set_s=1.865 get_s=1.812 logical_bytes=688890 peak_rss_kib=129168
```

benchmark_final.py SHA-256: 7076b6ee970ecb1829c6b0c35ce3eb5b1542c368b879ae204af7d59118b40123. 시간·RSS는 환경별로 달라진다. 자원 여유가 있는 격리 환경에서만 실행한다.

## 실습 12.4 — 제출 자료와 직접 설명

- [ ] 일곱 제품 모듈·실행 안내·필수 명령 10종
- [ ] 실제 명령·시험 출력, 환경·날짜·커밋
- [ ] 해시 충돌·부하율·노드 연결·힙 만료·LRU·메모리 계산 설명
- [ ] LFU 확장 및 오버헤드의 차이, 지연 삭제 한계 설명
- [ ] 사용자 직접 재현 및 평가 인수(현행 최소 버전 CI PASS)

사용자 수행과 공식 인수는 NOT_VERIFIED. 제12장 이후 새로운 장을 추가하지 않는다.

설명 점검: E16은 해시/재해싱·TTL·메모리 병목뿐 아니라 키 기반 샤딩, 독립 프로세스 병렬화, CLI/네트워크 I/O 제약과 개선, 정확성·측정 방법을 직접 설명한다. E17은 공식 UTF-8 산식에서 오버헤드 포함 모델로 바꿀 때 INFO 수치와 LRU/ OOM 판단, 시험 기대값 및 채점 기준이 달라지는 이유를 설명한다. [교안 12장](../chapters/12-deliverables-and-technical-explanation.md). 현행 제품의 시험·문서 검사는 저장소 루트에서 `python3 -B -m unittest discover -s tests -v`, `python3 -B scripts/check_docs.py`로 진행한다.
