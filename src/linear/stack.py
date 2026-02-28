class Stack:
    def __init__(self):
        self.items = []
        self.min_item = []

    def push(self, item):
        self.items.append(item)
        if not self.min_item or item <= self.min_item[-1]:
            self.min_item.append(item)

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")

        value = self.top()

        # check in min for sync pop
        if value == self.min_item[-1]:
            self.min_item.pop()

        return self.items.pop()

    def top(self):
        if not self.items:
            raise IndexError("top from empty stack")

        return self.items[-1]

    def min(self):
        return self.min_item[-1]