from linear.static_array import insertEnd, insertMiddle, removeMiddle


def test_insert_end_adds_element():
    # Arrange
    capacity = 5
    arr = [0] * capacity
    length = 0

    # Act
    insertEnd(arr, 10, length, capacity)
    length += 1

    # Assert
    assert arr[:length] == [10]


def test_insert_middle_shifts_elements_right():
    # Arrange
    capacity = 5
    arr = [1, 2, 3, 0, 0]
    length = 3

    # Act
    insertMiddle(arr, 1, 99, length)
    length += 1

    # Assert
    assert arr[:length] == [1, 99, 2, 3]


def test_remove_middle_shifts_elements_left():
    # Arrange
    arr = [1, 2, 3, 0, 0]
    length = 3

    # Act
    removeMiddle(arr, 1, length)
    length -= 1

    # Assert
    assert arr[:length] == [1, 3]
