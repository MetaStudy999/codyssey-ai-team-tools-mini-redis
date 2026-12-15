class ListNode:
    """이전·다음 노드 및 소유 리스트를 기억하여 빠른 연결 변경을 돕는다."""
    __slots__ = ('data', 'prev', 'next', '_owner')

    def __init__(self, data):
        self.data = data
        self.prev = self.next = self._owner = None


# 기존 실습과 시험의 Node import를 유지한다.
Node = ListNode


class DoublyLinkedList:
    """LRU에서 머리는 최근 사용, 꼬리는 가장 오래된 사용을 나타낸다."""
    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def _attach_front(self, node):
        """분리된 노드를 머리에 연결한다. 노드 개수는 호출자가 관리한다."""
        node.prev, node.next = None, self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node

    def _detach(self, node):
        """이전·다음 노드 연결을 복구하며 대상 노드를 분리한다."""
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
        node.prev = node.next = None

    def _require_owned(self, node):
        """다른 리스트나 이미 삭제된 노드의 변경을 거부한다."""
        if not isinstance(node, ListNode) or node._owner is not self:
            raise ValueError('node does not belong to this list')

    def insert_front(self, data):
        """입력 데이터를 머리에 연결하고 생성한 노드 참조를 반환한다."""
        node = ListNode(data)
        self._attach_front(node)
        node._owner = self
        self.size += 1
        return node

    def insert_back(self, data):
        """입력 데이터를 꼬리에 연결하고 생성한 노드 참조를 반환한다."""
        node = ListNode(data)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        node._owner = self
        self.size += 1
        return node

    def remove_front(self):
        """제거한 데이터 또는 비어 있으면 None을 반환한다."""
        return None if self.head is None else self.remove_node(self.head)

    def remove_back(self):
        """제거한 데이터 또는 비어 있으면 None을 반환한다."""
        return None if self.tail is None else self.remove_node(self.tail)

    def remove_node(self, node):
        """소유 노드 참조로 O(1) 삭제 후 데이터를 반환한다. 잘못된 노드는 거부한다."""
        self._require_owned(node)
        self._detach(node)
        node._owner = None
        self.size -= 1
        return node.data

    def move_to_front(self, node):
        """노드 수와 객체 참조를 유지하면서 머리로 이동하고 해당 노드를 반환한다."""
        self._require_owned(node)
        if node is not self.head:
            self._detach(node)
            self._attach_front(node)
        return node
