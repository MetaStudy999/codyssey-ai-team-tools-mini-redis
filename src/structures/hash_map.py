# 해시맵(Hash Map): 키(key)로 값(value)을 빠르게 찾는 자료구조이다.
# 버킷(bucket)은 해시값으로 정해지는 배열의 한 칸이다.
# 다른 키가 같은 버킷에 들어가면 충돌(collision)이 발생하며,
# 이 구현은 next로 연결하는 단방향 연결(체이닝, Chaining)으로 해결한다.
class HashEntry:
    """충돌 체인의 키, 값, 다음 엔트리를 보관한다."""
    def __init__(self, key, value, next_entry=None):
        # key는 이름, value는 저장 대상, next는 같은 버킷 안의 다음 항목이다.
        # next_entry가 None이면 이 항목 뒤에 연결된 것이 없다는 뜻이다.
        self.key, self.value, self.next = key, value, next_entry


# 기존 실습에서 사용하는 이름을 별칭으로 보존한다.
Entry = HashEntry


class HashMap:
    """충돌은 체이닝으로 해결하며 부하율 0.75를 초과하면 2배 확장한다."""
    def __init__(self, capacity=4):
        """초기 버킷 수를 받고 빈 해시맵을 만든다. capacity는 양수이다."""
        # capacity는 버킷의 총 개수이다. 기본값은 4칸(0, 1, 2, 3)이다.
        # 0칸이면 인덱스 계산에서 0으로 나누게 되므로 양수만 허용한다.
        if capacity < 1:
            raise ValueError('positive capacity required')
        # None은 아직 비어 있는 칸이다. count는 버킷 수가 아닌 실제 키 개수이다.
        self.buckets = [None] * capacity
        self.count = 0

    def _hash(self, key):
        """UTF-8 각 바이트를 31배 누적해 32비트 해시 값을 계산한다."""
        # 문자열을 UTF-8 바이트로 바꿔 바이트 하나씩 처리한다.
        # 예: a는 97, aa는 97×31+97=3104이다.
        # & 0xffffffff는 결과에서 하위 32비트만 남겨 값의 범위를 제한한다.
        h = 0
        for byte in key.encode('utf-8'):
            h = (31 * h + byte) & 0xffffffff
        return h

    def _index(self, key):
        """문자열 키의 해시 값을 현재 버킷 수로 나눈 나머지를 반환한다."""
        # %는 나머지 연산자이다. 버킷이 4개면 가능한 번호는 0~3이다.
        # 예: a의 해시 97 % 4 = 1, 따라서 buckets[1]을 사용한다.
        # 다른 키 e도 101 % 4 = 1이므로 같은 버킷에 들어갈 수 있다.
        return self._hash(key) % len(self.buckets)

    def _find(self, key):
        """해당 버킷의 충돌 연결을 따라 키가 같은 엔트리 또는 None을 반환한다."""
        # 정해진 버킷의 첫 항목부터 시작해 같은 키인지 비교한다.
        # 예: buckets[1] → e → a → None이면 e와 a를 차례로 검사한다.
        # 키 길이를 고정하고 충돌이 잘 분산되면 평균 O(1), 한곳에 몰리면 O(n)까지 걸릴 수 있다.
        # O(1)은 키가 늘어도 평균 작업량이 일정하고, O(n)은 키 수에 비례한다는 뜻이다.
        node = self.buckets[self._index(key)]
        while node is not None:
            if node.key == key:
                return node
            node = node.next
        return None

    def put(self, key, value):
        """키가 있으면 값만 바꾸고, 없으면 새 엔트리를 연결한다(반환값 없음)."""
        # 먼저 같은 키가 있는지 확인한다. 예: SET a 123 후 SET a 456은
        # 새 키를 추가하는 것이 아니라 기존 값만 바꾸므로 count는 그대로다.
        node = self._find(key)
        if node is not None:
            node.value = value
            return
        index = self._index(key)
        # 새 항목을 버킷의 맨 앞에 붙인다. 기존 첫 항목을 next로 연결하므로
        # 충돌하더라도 이미 들어 있던 다른 키를 잃지 않는다.
        self.buckets[index] = HashEntry(key, value, self.buckets[index])
        self.count += 1
        # 부하율(Load Factor) = 실제 키 개수 / 버킷 개수.
        # 4개 버킷에 3개 키는 3/4=0.75로 유지, 4개 키는 1.0으로 확장한다.
        # 나눗셈 대신 정수 곱셈을 써서 0.75 초과인지 판단한다.
        if self.count * 4 > len(self.buckets) * 3:
            self._resize()

    def _resize(self):
        """버킷을 두 배로 늘리고 모든 기존 엔트리의 위치를 다시 계산한다."""
        # 버킷 수가 늘어나면 나머지 계산의 기준도 바뀐다.
        # 따라서 기존 주소를 그대로 복사하지 않고 모든 키의 위치를 다시 계산한다.
        old = self.buckets
        self.buckets = [None] * (2 * len(old))
        for head in old:
            node = head
            while node is not None:
                # next를 바꾸기 전에 기존 체인의 다음 항목을 저장해야 나머지 항목을 잃지 않는다.
                following = node.next
                # 새 버킷 수를 기준으로 인덱스를 다시 계산하고 새 체인의 앞에 붙인다.
                # 항목을 새로 만들지 않고 기존 객체를 옮기므로 count는 변하지 않는다.
                index = self._index(node.key)
                node.next = self.buckets[index]
                self.buckets[index] = node
                node = following

    def get(self, key):
        """키의 저장 값 또는 존재하지 않을 때 None을 반환한다."""
        node = self._find(key)
        # 검색 결과가 없으면 None, 있으면 해당 항목이 가진 값을 돌려준다.
        return None if node is None else node.value

    def contains(self, key):
        """값이 None이어도 키의 존재 여부를 불리언으로 반환한다."""
        # 키의 존재 여부만 검사한다. 저장 값이 None이어도 항목이 있으면 True이다.
        return self._find(key) is not None

    def remove(self, key):
        """지정 키를 체인에서 분리한다. 삭제 성공 여부(True/False)를 반환한다."""
        index = self._index(key)
        # node는 현재 확인 중인 항목, prev는 바로 앞 항목이다.
        # 예: e → a → None에서 a를 삭제하려면 e.next를 None으로 바꾼다.
        node, prev = self.buckets[index], None
        while node is not None:
            if node.key == key:
                # 맨 앞 항목을 지울 때는 버킷의 첫 참조를 다음 항목으로 바꾼다.
                # 중간이나 끝이면 이전 항목이 다음 항목을 가리키도록 연결을 잇는다.
                if prev is None:
                    self.buckets[index] = node.next
                else:
                    prev.next = node.next
                # 삭제한 항목의 연결을 끊고 실제 키 개수를 하나 줄인다.
                node.next = None
                self.count -= 1
                return True
            # 찾는 키가 아니면 이전/현재 항목을 한 칸씩 이동한다.
            prev, node = node, node.next
        return False

    def keys(self):
        """현재 버킷들을 순회하여 키 목록을 반환한다(정렬 순서 보장 없음)."""
        # 실제 키 개수만큼 결과 배열을 확보한 뒤 모든 버킷과 체인을 순회한다.
        # 버킷 수가 B, 키 수가 N이면 O(B+N) 시간이 걸리며 정렬하지 않는다.
        result = [None] * self.count
        i = 0
        for head in self.buckets:
            node = head
            while node is not None:
                result[i] = node.key
                i += 1
                node = node.next
        return result

    def size(self):
        """현재 저장한 키 개수를 정수로 반환한다."""
        # 이미 관리 중인 count를 읽으므로 키를 전부 세지 않고 O(1)에 반환한다.
        return self.count
