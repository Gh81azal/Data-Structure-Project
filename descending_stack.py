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
        temp = []
        while self.stack and self.stack[-1] < data:
            temp.append(self.stack.pop())
        self.stack.append(data)
        while temp:
            self.stack.append(temp.pop())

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
            return
        for x in self.stack:
            print(x, end=" ")
        print()


# تست
s = Stack()
a = [1, 98, 23, 5, 10, 37, 2, 3, 9, 56, 8, 6]
for x in a:
    s.push(x)

print("Stack after sorted push (descending):")
s.display()
