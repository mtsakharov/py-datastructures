import pytest
from linear.stack import Stack


class TestStack:

    def test_push_and_top(self):
        # Arrange
        stack = Stack()

        # Act
        stack.push(1)
        stack.push(2)
        stack.push(3)

        # Assert
        assert stack.top() == 3

    def test_pop_returns_last_element(self):
        stack = Stack()
        stack.push(10)
        stack.push(20)

        value = stack.pop()

        assert value == 20
        assert stack.top() == 10

    def test_min_tracking(self):
        stack = Stack()
        stack.push(5)
        stack.push(3)
        stack.push(7)

        assert stack.min() == 3

        stack.pop()
        assert stack.min() == 3

        stack.pop()
        assert stack.min() == 5

    def test_duplicate_min_values(self):
        stack = Stack()
        stack.push(2)
        stack.push(2)

        assert stack.min() == 2

        stack.pop()
        assert stack.min() == 2

    def test_pop_empty_raises(self):
        stack = Stack()

        with pytest.raises(IndexError):
            stack.pop()

    def test_top_empty_raises(self):
        stack = Stack()

        with pytest.raises(IndexError):
            stack.top()


@pytest.mark.parametrize("values, expected_min", [
    ([5, 3, 8, 1], 1),
    ([10, 9, 8], 8),
    ([2, 2, 2], 2),
])
def test_min_with_various_inputs(values, expected_min):
    stack = Stack()

    for v in values:
        stack.push(v)

    assert stack.min() == expected_min