# 실제 CLI 실행 기록 시각화

`scripts/capture_cli.py`가 Linux 가상 터미널(PTY)에서 실제 제품을 실행해 명령 입력과 원본 출력을 캡처했다. PNG는 그 텍스트를 동일 순서로 렌더링한 정적 화면이다. OS의 터미널 창을 직접 촬영한 스크린샷은 아니다. 가짜 명령 결과나 예상 출력은 포함하지 않았다.

| 시나리오 | 원본 텍스트 | 시각 자료 |
|---|---|---|
| 필수 10종 및 실제 1초 만료 | [CLI 원본](../../docs/evidence/captures/cli-functional.txt) | [실제 기록 렌더링](cli-functional.png) |
| 잘못된 명령·인자·정수·OOM | [오류 원본](../../docs/evidence/captures/cli-errors.txt) | [오류 기록 렌더링](cli-errors.png) |

[재현 명령과 검증 결과](../../docs/evidence/evaluation-readiness.md).
