# Python arrays are dynamic by default, but this is an example of resizing.
class DynamicArray(object):
    def __init__(self, size):
        self.capacity = 2
        self.length = 0
        self.arr = [0] * 2

    def get(self, i: int) -> int:
        if i < 0 or i >= self.length:
            raise IndexError("Index out of bounds")
        return self.arr[i]

    def put(self, i: int, val: int) -> None:
        if i < 0 or i >= self.length:
            raise IndexError("Index out of bounds")
        self.arr[i] = val

    def resize(self) -> None:
        self.capacity *= 2
        new_arr = [None] * self.capacity

        for i in range(self.length):
            new_arr[i] = self.arr[i]

        self.arr = new_arr

    def pushback(self, val: int) -> None:
       if self.length == self.capacity:
           self.resize()

       self.arr[self.length] = val
       self.length += 1

    def loopback(self) -> None:
        if self.length == 0:
            raise IndexError("Index out of bounds")

        value = self.arr[self.length - 1]
        self.arr[self.length - 1] = None
        self.length -= 1
        return value

    def is_empty(self) -> bool:
        return self.length == 0

    def is_full(self) -> bool:
        return self.length == self.capacity

    def get_size(self) -> int:
        return self.length

    def print_array(self) -> None:
        for i in range(self.length):
            print(self.arr[i])

    def get_capacity(self) -> int:
        return self.capacity