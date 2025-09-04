#^ ADT:=An ADT is a user-defined data type where we define  what operations can be performed
#^  on the data, but not how those operations are implemented internally.
#^ Example:= Stack ,Queue


class Stack:
    def __init__(self):
        self._items = []   # Internal implementation (hidden)

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0


# Using Stack (user only sees abstract operations)
s = Stack()
s.push(10)
s.push(20)
print(s.peek())   # 20
print(s.pop())    # 20
print(s.pop())    # 10