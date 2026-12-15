"""기존 성능 측정 경로 호환. 새 경로는 benchmarks/measure_engine.py."""
import sys
from benchmarks.measure_engine import main

if __name__ == "__main__":
    main(int(sys.argv[1]))
