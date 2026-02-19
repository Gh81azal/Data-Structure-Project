class Stack:
    def __init__(self, limit=100):
        self.stack = []
        self.limit = limit

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        if len(self.stack) >= self.limit:
            print("stack is full")
            return
        self.stack.append(data)

    def pop(self):
        if self.is_empty():
            print("stack is empty")
            return None
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            print("stack is empty")
            return None
        return self.stack[-1]

    def display(self):
        if self.is_empty():
            print("stack is empty")
        else:
            for x in self.stack:
                print(x, end=" ")
            print()

    def odd_even(self):
        odd = []
        even = []
        while not self.is_empty():
            x = self.pop()
            if x % 2 == 0:
                even.append(x)
            else:
                odd.append(x)

        odd.sort()
        even.sort()

        for x in reversed(even):
            self.push(x)
        for x in reversed(odd):
            self.push(x)


s = Stack()
a = [1, 98, 23, 5, 10, 37, 2, 3, 9, 56, 8, 6]
for x in a:
    s.push(x)

s.display()

s.odd_even()
s.display()
