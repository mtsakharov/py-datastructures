from linear.dynamic_array import DynamicArray

def test_initial_state():
    arr = DynamicArray(2)

    assert arr.get_size() == 0
    assert arr.get_capacity() == 2
    assert arr.is_empty() is True

def test_pushback_increases_size():
    arr = DynamicArray(2)

    arr.pushback(10)
    arr.pushback(20)

    assert arr.get_size() == 2
    assert arr.get(0) == 10
    assert arr.get(1) == 20


def test_resize_doubles_capacity():
    arr = DynamicArray(2)

    arr.pushback(1)
    arr.pushback(2)

    old_capacity = arr.get_capacity()

    arr.pushback(3)

    assert arr.get_capacity() == old_capacity * 2
    assert arr.get_size() == 3
    assert arr.get(2) == 3


def test_loopback_returns_last_element():
    arr = DynamicArray(2)

    arr.pushback(5)
    arr.pushback(10)

    value = arr.loopback()

    assert value == 10
    assert arr.get_size() == 1
    assert arr.get(0) == 5


