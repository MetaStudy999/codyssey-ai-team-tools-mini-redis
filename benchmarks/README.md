# 성능 및 기억공간 측정

Linux 저장소 루트에서 실행한다. 외부 Redis나 서비스 의존성이 없다.

```bash
python3 -B -m benchmarks.measure_engine 1000
python3 -B -m benchmarks.measure_engine 10000
python3 -B -m benchmarks.measure_engine 100000
```

각 프로세스에서 key/value 저장, 조회, 버킷 충돌 분포, 논리 메모리, 최대 RSS, 동일 기한 만료 정리를 측정한다. TTL은 주입된 가상 시계로 재현하여 실제 대기시간을 측정에 포함하지 않는다. 시간은 한 환경의 관측값이며 성능 보증이 아니다. [측정 결과](../docs/evidence/verification.md).
