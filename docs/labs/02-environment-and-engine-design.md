# B5-1 제2장 실습. 개발환경과 저장 엔진 설계

> 실습 V1.1 · 초판 환경 예제. 현행 통합 제품: 필수 명령 10종·필수 요구사항 8묶음 검증, Python 3.8/3.12 각각 80/80 PASS ([기준 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis/actions/runs/49644255859)). 학습자 직접 수행·공식 재평가는 미확인.

현재 결과와 학습 지침은 [최신 평가·교안 정리](../evaluation/curriculum-readiness.md)를 참고한다. 본문의 독립 예제·초판 측정값은 당시 학습 기록이며 현재 제품 시험과는 구분한다. 독립 예제는 새 임시 폴더에서만 실행하고 저장소의 제품 파일을 덮어쓰지 않는다. 현행 제품은 저장소 루트에서 `python3 -B main.py`, `python3 -B -m unittest discover -s tests -v`로 확인한다.

[교안](../chapters/02-environment-and-engine-design.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**목표:** Python 3.8 이상과 격리 가상환경을 확인한다. 자료구조·저장 엔진·CLI의 책임과 데이터 흐름을 설명한다. 금지 자료형을 구분하고 복잡도 및 단위 시험 계획을 작성한다.

**준비:** Bash, Git, Python 3.8 이상. 예상 30~60분. 임시 작업 환경만 사용한다.

## 실습 2.1 — 버전과 프로젝트 가상환경 준비

실행 위치: 미션 저장소 최상위. 먼저 버전을 확인한다.

```bash
pwd
git rev-parse HEAD
python3 --version
python3 -c 'import sys; print(sys.executable); assert sys.version_info >= (3, 8), "Python 3.8+ required"'
```

sys.executable은 실제 인터프리터 경로를 보여 준다. assert는 최소 버전 미충족 시 오류를 낸다.

다음은 별도 임시 작업 디렉터리에서 가상환경을 만들고 확인하는 안전한 예제다. 운영 시스템 패키지는 바꾸지 않는다.

```bash
work=$(mktemp -d)
printf 'Practice workspace: %s\n' "$work"
python3 -m venv "$work/.venv"
"$work/.venv/bin/python" --version
"$work/.venv/bin/python" -c 'import sys; print(sys.prefix); print(sys.base_prefix)'
```

-m venv는 격리된 실행 환경을 생성한다. sys.prefix와 sys.base_prefix가 다르면 보통 가상환경이다. venv 모듈이 없으면 사용 중인 배포판의 설치 방법을 확인하고 승인된 환경에서만 준비한다. 실습 후 임시 경로를 확인하여 본인이 만든 폴더만 정리한다.

## 실습 2.2 — 배열 저장소와 모듈 계약 체험

다음 코드는 해시맵 구현이 아닌 인덱스 접근 원리 예제다.

```bash
python3 - <<'PY'
capacity = 4
buckets = [None] * capacity
buckets[1] = 'example'
assert len(buckets) == 4
assert buckets[1] == 'example'
print('array length:', len(buckets))
print('index 1:', buckets[1])
PY
```

예상 출력은 array length: 4와 index 1: example이다. 리스트를 키-값 저장소로 대체한 것이 아니다. 버킷의 초기 크기와 인덱스 접근을 설명한다.

## 실습 2.3 — 단위 시험 기초

아래는 자료구조 본체가 아닌 학습용 바이트 계산 함수의 독립 시험이다.

```bash
python3 - <<'PY'
import unittest

def entry_bytes(key, value):
    """Return the UTF-8 byte length of key and value."""
    return len(key.encode('utf-8')) + len(value.encode('utf-8'))

class ByteTests(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(entry_bytes('user:1', 'Alice'), 11)
    def test_korean(self):
        self.assertEqual(entry_bytes('한', '값'), 6)
    def test_empty(self):
        self.assertEqual(entry_bytes('', ''), 0)

unittest.main(argv=['practice'])
PY
```

unittest.TestCase는 시험 단위, assertEqual은 기대값과 실제값의 비교다. 예상은 Ran 3 tests와 OK이다. 빈 문자열 길이 시험이 실제 CLI에서 빈 키가 허용된다는 뜻은 아니다. 공식 저장 엔진의 기능 성공을 입증하지 않는다.

## 실습 2.4 — 구현 전 시험 및 문서 설계

| 시험 | 예상 기준 |
|---|---|
| 리스트 빈/단일 노드 | 링크와 head/tail 일관성 |
| 같은 버킷의 두 키 | 서로 다른 값 조회 |
| 부하율 0.75 및 초과 | 초과 시 두 배 확장 |
| 최소 힙 만료 순서 | 가장 이른 만료가 먼저 |
| SET/GET/DEL 및 TTL | 상태·메모리·순서 일관성 |
| 금지 자료형 검사 | 실제 구현 소스에서 확인 |

이 표를 설계 기록으로 사용하고 구현 후 시험 코드와 실제 결과를 연결한다. 실행 파일이 없는 상태에서 python main.py를 실행하거나 가짜 PASS를 기록하지 않는다.

오류 대응: Python 버전 불충족은 다음 작업 전에 해결한다. 단위 시험 실패 시 입력/기대값/실제값을 비교한다. venv 설치 실패는 시스템 Python 수정이나 sudo pip 대신 별도 환경 준비로 해결한다.

## 실습 완료 체크리스트

- [ ] Python 버전·가상환경 확인
- [ ] 자료구조/모듈의 역할 및 제한을 설명
- [ ] 교육 예제 실행 및 기대값과 실제값 비교
- [ ] 관련 평가 질문 및 실제 시험 계획 확인

## 실제 수행 기록

| 항목 | 기록 |
|---|---|
| 날짜·환경·커밋 | 미기록 |
| 명령·실제 출력 | 미실행 |
| 오류·조치 | 미확인 |
| 사용자 직접 재현 | NOT_VERIFIED |

교육 예제 성공은 실제 Mini 프로그램의 기능 PASS가 아니다.
