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

        if not self.stack:
            self.stack.append(data)
            return

        if data % 2 != 0:  # اگر عدد فرد است
            temp_even = []
            while self.stack and self.stack[-1] % 2 == 0:
                temp_even.append(self.stack.pop())

            temp_odd = []
            while self.stack and self.stack[-1] > data:
                temp_odd.append(self.stack.pop())

            self.stack.append(data)

            while temp_odd:
                self.stack.append(temp_odd.pop())
            while temp_even:
                self.stack.append(temp_even.pop())
        else:  # اگر عدد زوج است
            temp_even = []
            while self.stack and self.stack[-1] > data and self.stack[-1] % 2 == 0:
                temp_even.append(self.stack.pop())

            self.stack.append(data)

            while temp_even:
                self.stack.append(temp_even.pop())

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
            print("empty")
        else:
            print("Stack content:", *self.stack)


s = Stack()
while True:
    try:
        number = int(input("Enter number or -1 to exit: "))
    except ValueError:
        print("Enter a valid integer")
        continue
    if number == -1:
        break
    s.push(number)

s.display()
