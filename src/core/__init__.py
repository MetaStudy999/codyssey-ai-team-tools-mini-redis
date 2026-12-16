# 엔진은 기본 기능 → 메모리 관리 → 유효기간 관리 순서로 기능을 확장한다.
# TTLEngine은 MemoryEngine을, MemoryEngine은 Engine을 상속한다.
"""명령 및 저장, 메모리와 만료 정책을 처리하는 핵심 엔진."""
