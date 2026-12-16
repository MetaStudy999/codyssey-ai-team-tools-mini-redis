# 최소 힙(Min Heap): 가장 작은 원소를 항상 배열의 첫 칸에 두는 자료구조이다.
# 유효기간(Time To Live, TTL)에서 가장 먼저 만료될 (만료 시각, 키)를 빠르게 찾는다.
# 전체 배열이 정렬되는 것은 아니며 모든 부모가 자신의 자식보다 작거나 같은 구조이다.
class MinHeap:
    """(만료 시각, 키) 쌍을 배열에 저장하고 가장 작은 값을 루트에 둔다."""
    def __init__(self):
        # 처음에는 4칸을 확보한다. _size는 실제 원소 수이며 배열의 용량과 다르다.
        self._items = [None] * 4
        self._size = 0

    def size(self):
        """실제 저장된 힙 원소 수를 반환한다(배열 용량과 다르다)."""
        # 이미 저장한 개수를 읽으므로 O(1)이다. 지연 삭제된 예약도 힙에 남아 있으면 포함한다.
        return self._size

    def peek(self):
        """가장 작은 만료 쌍을 삭제 없이 읽고, 비어 있으면 None을 반환한다."""
        # 루트(root)는 배열의 0번 칸이다. 비어 있으면 None을 반환한다.
        # 최솟값을 제거하지 않고 바로 확인하므로 O(1)이다.
        return self._items[0] if self._size else None

    def push(self, item):
        """(만료 시각, 키)를 삽입하고 필요하면 배열을 2배 확장한다."""
        # 배열의 빈 칸이 없으면 용량을 두 배로 확보하고 기존 원소를 복사한다.
        # 복사하는 확장 순간에는 O(n)이 걸리며 일반 삽입은 아래에서 위로 이동한다.
        if self._size == len(self._items):
            larger = [None] * (2 * len(self._items))
            for i in range(self._size):
                larger[i] = self._items[i]
            self._items = larger
        # 빈 마지막 위치에 새 원소를 넣고 부모보다 작으면 위로 올린다.
        # 예: 힙에 (10,a),(20,b)가 있을 때 (5,c)를 넣으면 루트까지 올라간다.
        i = self._size
        self._items[i] = item
        self._size += 1
        self._heapify_up(i)

    def pop(self):
        """최솟값을 꺼내고 힙 순서를 복원한다. 비어 있으면 None이다."""
        # 비어 있는 힙에서는 꺼낼 원소가 없으므로 None을 반환한다.
        if not self._size:
            return None
        # 최솟값을 보관한 다음 마지막 원소를 꺼내 빈 루트 자리로 옮긴다.
        # _size를 1 줄이고 기존 마지막 칸을 None으로 비워 참조를 해제한다.
        result = self._items[0]
        self._size -= 1
        last = self._items[self._size]
        self._items[self._size] = None
        # 삭제 후 원소가 남아 있을 때만 루트를 채우고 아래쪽으로 순서를 복원한다.
        if self._size:
            self._items[0] = last
            self._heapify_down(0)
        return result

    def _heapify_up(self, i):
        """새 원소가 부모보다 작으면 교환하며 위로 올린다."""
        while i > 0:
            # 0번부터 시작하는 배열에서 부모 인덱스는 (i-1)//2이다.
            # //는 정수 몫을 구한다. 예: i=2의 부모는 0번이다.
            parent = (i - 1) // 2
            # 부모가 작거나 같으면 힙 규칙을 이미 만족하므로 멈춘다.
            # 쌍(tuple) 비교는 만료 시각을 우선하고 같으면 키 문자열로 비교한다.
            if self._items[parent] <= self._items[i]:
                break
            # 부모보다 작으면 두 원소를 교환한 뒤 현재 위치를 부모로 바꾼다.
            # 최대 높이만큼 이동하므로 일반적인 시간 복잡도는 O(log n)이다.
            self._items[parent], self._items[i] = self._items[i], self._items[parent]
            i = parent

    def _heapify_down(self, i):
        """작은 자식과 교환하며 루트 교체 후 힙 순서를 복원한다."""
        # 왼쪽 자식 인덱스는 2*i+1, 오른쪽 자식은 2*i+2이다.
        # 왼쪽 자식이 실제 원소 범위 밖이면 자식이 없으므로 종료한다.
        while 2 * i + 1 < self._size:
            child = 2 * i + 1
            right = child + 1
            # 오른쪽 자식도 존재하면 두 자식 중 더 작은 쪽을 고른다.
            if right < self._size and self._items[right] < self._items[child]:
                child = right
            # 현재 원소가 더 작은 자식보다도 작거나 같으면 정리할 필요가 없다.
            if self._items[i] <= self._items[child]:
                break
            # 그렇지 않으면 작은 자식과 교환하면서 아래로 내려간다.
            # 루트에 가장 작은 원소가 오도록 복원하는 데 O(log n)이 걸린다.
            self._items[i], self._items[child] = self._items[child], self._items[i]
            i = child
