# 이중 연결 리스트(Doubly Linked List): 각 노드가 앞뒤 노드를 기억하는 구조이다.
# 최근에 가장 오래 사용하지 않은 항목부터 제거하는 정책(Least Recently Used, LRU)에 사용한다.
# 예: head → [c] ↔ [b] ↔ [a] ← tail 이라면 a가 제거 후보이다.
class ListNode:
    """이전·다음 노드 및 소유 리스트를 기억하여 빠른 연결 변경을 돕는다."""
    # 노드가 가질 속성(필드)을 정한다. _owner는 이 노드가 속한 리스트이다.
    __slots__ = ('data', 'prev', 'next', '_owner')

    def __init__(self, data):
        # data는 노드에 담는 내용이다. Mini Redis에서는 문자열 키를 저장한다.
        # prev/next는 이전/다음 노드의 참조이며, None은 아직 연결되지 않았다는 뜻이다.
        self.data = data
        self.prev = self.next = self._owner = None


# 기존 실습과 시험의 Node import를 유지한다.
Node = ListNode


class DoublyLinkedList:
    """LRU에서 머리는 최근 사용, 꼬리는 가장 오래된 사용을 나타낸다."""
    def __init__(self):
        # head는 첫 노드(가장 최근 사용), tail은 마지막 노드(가장 오래 사용하지 않음).
        # 빈 리스트는 양쪽 모두 None이고, size는 노드 수 0에서 시작한다.
        self.head = self.tail = None
        self.size = 0

    def _attach_front(self, node):
        """분리된 노드를 머리에 연결한다. 노드 개수는 호출자가 관리한다."""
        # 새 머리는 앞 노드가 없고 다음 노드는 기존 머리이다.
        node.prev, node.next = None, self.head
        # 처음 삽입하는 노드라면 head와 tail 모두 같은 노드를 가리킨다.
        # 이미 노드가 있으면 기존 head의 prev도 새 노드로 맞춘다.
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node

    def _detach(self, node):
        """이전·다음 노드 연결을 복구하며 대상 노드를 분리한다."""
        # 예: A ↔ B ↔ C에서 B를 떼려면 A.next=C, C.prev=A로 잇는다.
        # 앞 노드가 없으면 B가 머리였으므로 head부터 갱신한다.
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        # 뒤 노드가 없으면 기존 꼬리를 제거하는 경우이므로 tail을 갱신한다.
        # 그 외에는 뒤 노드의 prev를 기존 앞 노드로 연결한다.
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
        # 떼어 낸 노드의 양쪽 참조를 비운다. 노드 수는 호출한 메서드에서 처리한다.
        node.prev = node.next = None

    def _require_owned(self, node):
        """다른 리스트나 이미 삭제된 노드의 변경을 거부한다."""
        # isinstance는 노드 타입인지, is not self는 현재 리스트 소속이 아닌지 검사한다.
        # 잘못된 리스트에서 노드를 이동/삭제하면 연결이 망가질 수 있으므로 예외를 발생시킨다.
        if not isinstance(node, ListNode) or node._owner is not self:
            raise ValueError('node does not belong to this list')

    def insert_front(self, data):
        """입력 데이터를 머리에 연결하고 생성한 노드 참조를 반환한다."""
        # 노드를 만든 뒤 맨 앞에 연결하고 소속·개수를 기록한다.
        # 노드 참조를 반환하므로 엔진이 나중에 검색 없이 바로 이동할 수 있다.
        node = ListNode(data)
        self._attach_front(node)
        node._owner = self
        self.size += 1
        return node

    def insert_back(self, data):
        """입력 데이터를 꼬리에 연결하고 생성한 노드 참조를 반환한다."""
        node = ListNode(data)
        # 새 꼬리의 앞은 기존 꼬리이다. 비어 있으면 머리도 새 노드로 지정한다.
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
        # 빈 리스트면 None, 아니면 머리 노드를 직접 넘겨 삭제한다.
        return None if self.head is None else self.remove_node(self.head)

    def remove_back(self):
        """제거한 데이터 또는 비어 있으면 None을 반환한다."""
        # 꼬리를 바로 가리키고 있으므로 전체 노드를 순회할 필요가 없다.
        return None if self.tail is None else self.remove_node(self.tail)

    def remove_node(self, node):
        """소유 노드 참조로 O(1) 삭제 후 데이터를 반환한다. 잘못된 노드는 거부한다."""
        # 삭제할 노드를 이미 알고 있으므로 앞뒤 연결만 바꾼다.
        # 데이터 수와 관계없이 일정한 개수의 참조만 바꾸는 O(1) 연산이다.
        self._require_owned(node)
        self._detach(node)
        # 더 이상 이 리스트에 포함되지 않음을 표시해 중복 삭제를 막는다.
        node._owner = None
        self.size -= 1
        return node.data

    def move_to_front(self, node):
        """노드 수와 객체 참조를 유지하면서 머리로 이동하고 해당 노드를 반환한다."""
        self._require_owned(node)
        # 이미 머리라면 이동이 필요 없다. 예: c ↔ b ↔ a에서 a를 조회하면
        # a ↔ c ↔ b가 된다. 기존 노드를 떼어 앞으로 옮기므로 새 노드를 만들거나
        # size를 바꾸지 않는다. 해시맵이 준 노드 참조 덕분에 O(1)로 이동한다.
        if node is not self.head:
            self._detach(node)
            self._attach_front(node)
        return node
