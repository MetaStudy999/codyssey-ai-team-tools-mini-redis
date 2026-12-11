# 제2장. 개발 환경 및 프로젝트 준비

[전체 따라하기 목차](../README.md) · [이전 장: 제1장 미션 소개 및 Mini Redis 이해](B5-1-CHAPTER-01.md)

이번 장에서는 Ubuntu에서 Python 실행 환경을 확인하고, 기존 GitHub 저장소를 안전하게 준비한 뒤 자료구조별 파일을 구성한다. 실제 자료구조 구현은 제3장부터 진행한다.

아래 명령은 **Ubuntu 터미널에서 학습자가 실행하는 따라하기 예시**이다. iMac의 OrbStack Ubuntu와 Windows의 WSL2 Ubuntu에서 동일하게 사용할 수 있다. 기존 정상 개발 환경은 재설치하지 않는다.

## 2.1 Ubuntu 및 Python 3.8 이상 환경 확인

### 2.1.1 실습 환경 이해

| 구성 요소 | 역할 | 기준 |
|---|---|---|
| Ubuntu | Linux 개발 운영체제 | 기존 Ubuntu 환경 사용 |
| Python | Mini Redis 구현 언어 | 공식 미션 기준 3.8 이상 |
| Git | 소스코드 및 변경 이력 관리 | 설치되어 있으면 그대로 사용 |
| 터미널(Terminal) | 명령어 입력 및 프로그램 실행 | Ubuntu 셸 |
| VS Code | 소스코드 편집기 | 선택 사항, 기존 편집기 사용 가능 |
| 가상환경(Virtual Environment, venv) | 프로젝트별 Python 환경 분리 | 권장, 필수는 아님 |

실제 Redis 서버, Docker, 외부 데이터베이스, 웹 서버는 이 미션에 필요하지 않다. Python 표준 기능으로 자료구조와 명령줄 프로그램을 직접 구현한다.

### 2.1.2 Ubuntu 접속 및 운영체제 확인

iMac에서는 기존 OrbStack Ubuntu 터미널을 열고, Windows에서는 기존 WSL2 Ubuntu 터미널을 연다. macOS 또는 PowerShell 터미널에서 작업하는 경우 먼저 해당 Ubuntu 환경으로 접속한다.

```bash
cat /etc/os-release
uname -m
whoami
pwd
```

- `cat /etc/os-release`: Ubuntu 배포판과 버전 확인
- `uname -m`: CPU 아키텍처 확인
- `whoami`: 현재 로그인 계정 확인
- `pwd`: 현재 작업 폴더 확인

### 2.1.3 Python 및 Git 확인

```bash
command -v python3
python3 --version
command -v git
git --version
```

예상 출력 예시(설치된 버전에 따라 달라진다):

```text
/usr/bin/python3
Python 3.12.3
/usr/bin/git
git version 2.43.0
```

Python 버전이 미션 기준을 만족하는지 확인한다.

```bash
python3 -c 'import sys; print(sys.version.split()[0]); assert sys.version_info >= (3, 8), "Python 3.8 이상 필요"'
```

오류 없이 버전이 출력되면 미션의 최소 버전 조건을 충족한다. Python 3.8은 공식 미션의 최소 조건이며, 신규 환경에서 굳이 오래된 Python 버전을 설치할 필요는 없다. 현재 Ubuntu에서 지원하는 기존 Python 3.8 이상 버전을 사용한다.

### 2.1.4 필요한 패키지가 없는 경우

Python이나 Git이 없을 때만 관리자 권한이 이미 허용된 환경에서 필요한 패키지를 설치한다. 아래 명령은 암호 입력을 요청하지 않으며, 권한이 없으면 실패한다.

```bash
sudo -n apt-get update && sudo -n apt-get install -y python3 git python3-venv
```

관리자 권한 오류가 발생하면 설치를 중단하고 관리자에게 필요한 패키지 설치를 요청한다. 권한 정책을 변경하거나 시스템 Python을 삭제하지 않는다. 이미 Python과 Git이 정상 동작하면 이 명령을 실행할 필요가 없다.

## 2.2 GitHub 저장소와 프로젝트 폴더 준비

### 2.2.1 공식 프로젝트 위치

| 항목 | 내용 |
|---|---|
| 미션 | B5-1 Mini Redis |
| GitHub 저장소 | [codyssey-ai-team-tools-mini-redis](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis) |
| 기본 브랜치(Branch) | main |
| 권장 작업 경로 | ~/workspaces/codyssey-ai-team-tools-mini-redis |

GitHub의 저장소(Repository)는 원격 코드 및 문서의 변경 이력을 관리하는 공간이고, 로컬 저장소는 Ubuntu에서 실제 파일을 편집하고 실행하는 작업 공간이다.

### 2.2.2 기존 저장소 확인 또는 최초 복제(Clone)

기존 저장소가 있으면 그대로 사용한다. 폴더가 없을 때만 복제한다. 같은 이름의 일반 폴더가 이미 있는 경우에는 덮어쓰지 않는다.

```bash
(
  set -e
  repo_dir="$HOME/workspaces/codyssey-ai-team-tools-mini-redis"
  repo_url="https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-redis.git"

  mkdir -p "$HOME/workspaces"

  if [ -d "$repo_dir/.git" ] || [ -f "$repo_dir/.git" ]; then
    printf '기존 Git 저장소 사용: %s\n' "$repo_dir"
  elif [ -e "$repo_dir" ] || [ -L "$repo_dir" ]; then
    printf '기존 경로가 Git 저장소가 아닙니다. 변경하지 않습니다.\n' >&2
    exit 1
  else
    git clone --branch main "$repo_url" "$repo_dir"
  fi
)
```

복제가 성공했거나 기존 경로가 올바른 경우에만 다음 단계로 이동한다.

```bash
cd "$HOME/workspaces/codyssey-ai-team-tools-mini-redis"
pwd
git rev-parse --show-toplevel
git remote -v
git branch --show-current
git status --short --branch
```

원격 주소가 올바른 프로젝트인지, 현재 브랜치가 무엇인지, 저장하지 않은 변경사항이 있는지 먼저 확인한다.

### 2.2.3 원격 변경사항 확인 및 안전한 동기화

```bash
git fetch origin
git status --short --branch
git log -5 --oneline
```

`fetch`는 원격 변경 이력을 가져오지만 현재 작업 파일을 덮어쓰지 않는다.

현재 브랜치가 main이고 작업 파일에 변경사항이 없으며 원격 주소가 올바른 경우에만 다음 명령으로 원격 main의 변경을 반영할 수 있다.

```bash
if [ "$(git branch --show-current)" = main ] &&
   [ -z "$(git status --porcelain)" ]; then
  git merge --ff-only origin/main
else
  printf '현재 브랜치 또는 변경사항을 먼저 확인하세요. 자동 병합하지 않습니다.\n'
fi
```

`--ff-only`는 단순히 앞으로 이동할 수 있는 경우에만 병합한다. 이력이 갈라진 경우 실패하며, 강제 초기화(reset --hard)나 강제 푸시(push --force)를 하지 않는다.

다른 개발 브랜치에서 작업 중이라면 기존 브랜치를 유지하고 담당자와 동기화 방법을 결정한다.

### 2.2.4 Python 가상환경 준비(선택)

이 미션은 외부 Python 패키지 없이 진행할 수 있다. 기존 가상환경이 없고 환경 분리가 필요할 때만 프로젝트에 가상환경을 만든다.

```bash
if [ ! -e .venv ] && [ ! -L .venv ]; then
  python3 -m venv .venv
fi
```

생성이 정상적으로 완료되었고 기존 가상환경이 정상이라면 활성화한다.

```bash
source .venv/bin/activate
python --version
python -c 'import sys; print(sys.executable)'
```

사용을 끝내려면 `deactivate`를 실행한다. 가상환경이 없어도 이후 예제의 `python3` 명령은 실행할 수 있다. 가상환경 생성이 실패하면 기존 환경을 자동으로 삭제하지 말고 python3-venv 설치 여부부터 확인한다.

## 2.3 자료구조별 독립 모듈 및 파일 구성

### 2.3.1 목표 프로젝트 구조

아래는 공식 미션의 모듈 분리 요구를 충족하기 위한 **권장 구조**이다. 기존 프로젝트에 이미 동일한 역할의 파일이 있다면 해당 구조를 유지한다. 아래 파일들이 현재 GitHub에 모두 구현되어 있다는 의미는 아니다.

```text
codyssey-ai-team-tools-mini-redis/
├── README.md
├── docs/
│   ├── B5-1-TUTORIAL-TOC.md
│   ├── B5-1-CHAPTER-01.md
│   └── B5-1-CHAPTER-02.md
├── mini_redis/
│   ├── __init__.py
│   ├── doubly_linked_list.py
│   ├── hash_map.py
│   ├── min_heap.py
│   ├── engine.py
│   ├── cli.py
│   └── __main__.py
├── tests/
│   └── __init__.py
└── .gitignore
```

| 파일 | 담당 역할 | 구현 장 |
|---|---|---|
| doubly_linked_list.py | 이중 연결 리스트와 노드 관리 | 제3장 |
| hash_map.py | 해시 함수, 버킷, 충돌 처리 및 확장 | 제4장 |
| min_heap.py | 최소 힙과 만료 시각 정렬 | 제5장 |
| engine.py | 저장·조회·삭제, LRU 및 TTL 관리 | 제6~8장 |
| cli.py | 명령어 분석, 실행, 결과 출력 | 제9장 |
| __main__.py | 패키지를 실행하는 진입점(Entry Point) | 제9장 |
| __init__.py | Python 패키지 인식 | 제2장 |
| tests/ | 이후 기능별 실행 확인용 코드 | 이후 실습 |
| .gitignore | 생성 파일의 Git 추적 제외 | 제2장 |

### 2.3.2 기존 파일을 보호하며 기본 구조 생성

다음 명령은 Ubuntu 로컬 저장소 루트에서만 실행한다. 기존 파일을 삭제하거나 덮어쓰지 않는다. 프로젝트 구조가 이미 다르게 구성되어 있다면 먼저 기존 파일의 역할을 확인하고 아래 구조의 적용 여부를 결정한다.

```bash
(
  set -e
  repo_dir="$HOME/workspaces/codyssey-ai-team-tools-mini-redis"
  cd "$repo_dir"

  if [ "$(git rev-parse --show-toplevel)" != "$(pwd -P)" ]; then
    printf '저장소 루트에서 실행해야 합니다.\n' >&2
    exit 1
  fi

  mkdir -p mini_redis tests

  for file in \
    mini_redis/__init__.py \
    mini_redis/doubly_linked_list.py \
    mini_redis/hash_map.py \
    mini_redis/min_heap.py \
    mini_redis/engine.py \
    mini_redis/cli.py \
    mini_redis/__main__.py \
    tests/__init__.py
  do
    if [ -e "$file" ] || [ -L "$file" ]; then
      printf '기존 파일 유지: %s\n' "$file"
    else
      (set -C; printf '"""%s: 이후 장에서 구현."""\n' "$file" > "$file")
      printf '파일 생성: %s\n' "$file"
    fi
  done
)
```

위 명령은 비어 있는 구현 틀을 만든다. SET, GET 등의 실제 Mini Redis 기능을 구현한 것은 아니다.

### 2.3.3 Git 추적 제외 설정

`.gitignore`는 Git에 저장하지 않아도 되는 임시 파일을 지정하는 파일이다. 기존 파일이 있다면 내용을 확인하고 필요한 항목만 추가한다.

```bash
if [ ! -e .gitignore ] && [ ! -L .gitignore ]; then
  (set -C; printf '%s\n' '.venv/' '__pycache__/' '*.py[cod]' '.pytest_cache/' > .gitignore)
else
  cat .gitignore
fi
```

기존 파일에 필요한 규칙이 없는 경우 편집기로 누락 항목만 추가한다. 가상환경, 캐시 파일, 인증정보 등을 GitHub에 올리지 않는다.

### 2.3.4 모듈 연결 구조 이해

```mermaid
flowchart TD
    MAIN["__main__.py: 실행 진입점"] --> CLI["cli.py: 입력 및 출력"]
    CLI --> E["engine.py: 저장 엔진"]
    E --> H["hash_map.py: 키 검색"]
    E --> D["doubly_linked_list.py: 사용 순서"]
    E --> M["min_heap.py: 만료 순서"]
```

자료구조별 파일을 분리하면 각 기능을 독립적으로 개발하고 문제 발생 시 원인을 찾기 쉬워진다. Python 내장 dict, set, collections를 이용해 핵심 자료구조를 대신 구현하지 않는다는 공식 제한을 유지한다.

### 2.3.5 기본 환경 실행 확인

저장소 루트에서 아래 명령을 실행한다.

```bash
python3 -m compileall -q mini_redis tests

python3 -c 'import mini_redis.doubly_linked_list; import mini_redis.hash_map; import mini_redis.min_heap; import mini_redis.engine; import mini_redis.cli; print("모듈 가져오기 성공")'

git status --short
```

예상 출력 예시:

```text
모듈 가져오기 성공
```

문법 검사와 모듈 가져오기(import)가 성공해도 자료구조 구현이나 전체 프로그램 동작이 완료되었다는 뜻은 아니다. 현재 단계는 개발을 시작할 수 있는 구조를 준비하는 데 목적이 있다.

기존 파일에 이미 실행 코드나 의존성이 있다면 해당 코드에 맞춰 확인하며, 오류가 발생한 파일을 무조건 덮어쓰지 않는다.

제2장에서는 파일 구성과 개발 환경 준비까지만 수행한다. 소스코드 구현 및 Git 커밋·푸시는 사용자가 변경 범위를 확인한 후 진행한다. 다음 제3장에서는 이중 연결 리스트를 직접 구현한다.
