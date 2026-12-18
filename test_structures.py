from day03_stack import Stack
from day05_Node import LinkedList
from day06_hashmap import HashMap


def test_stack_basic():
    s = Stack()
    assert len(s) == 0
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert len(s) == 2
    assert s.top == 2
    assert s.pop() == 2
    assert len(s) == 1


def test_stack_pop_empty():
    s = Stack()
    assert s.pop() is None


def test_linkedlist_append():
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    assert len(ll) == 2
    assert str(ll) == "1 -> 2 -> None"


def test_linkedlist_eq():
    a = LinkedList()
    a.append(1)
    a.append(2)
    b = LinkedList()
    b.append(1)
    b.append(2)
    assert a == b
    b.append(3)
    assert a != b


def test_hashmap_put_get():
    h = HashMap(4)
    h.put("a", 1)
    h.put("b", 2)
    assert h.get("a") == 1
    assert h.get("b") == 2
    assert h.get("nope") is None


def test_hashmap_update_existing():
    h = HashMap(4)
    h.put("a", 1)
    h.put("a", 99)
    assert len(h) == 1          # 更新，不是新增
    assert h.get("a") == 99


def test_hashmap_resize():
    h = HashMap(4)
    for i in range(20):
        h.put(i, i * i)
    assert len(h) == 20
    assert h.get(13) == 169     # 扩容后旧元素还能找到