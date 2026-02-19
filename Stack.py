class Stack:
    def __init__(self, limit=100):
        self.items = []
        self.limit = limit

    def top(self):
        if not self.items:
            print("stack empty")
            return -1
        return self.items[-1]

    def push(self, value):
        if len(self.items) >= self.limit:
            print("stack full")
            return -1
        if value % 2 == 0:
            self.items.insert(0, value)  # عدد زوج جلو گذاشته می‌شود
        else:
            self.items.append(value)     # عدد فرد عقب گذاشته می‌شود

    def pop(self):
        if not self.items:
            print("stack empty")
            return -1
        return self.items.pop()  # حذف از بالا

    def pop_bottom(self):
        if not self.items:
            print("stack empty")
            return -1
        return self.items.pop(0)  # حذف از پایین

    def exists(self, value):
        return value in self.items

    def replace_all(self, old, new):
        for i in range(len(self.items)):
            if self.items[i] == old:
                self.items[i] = new

    def display_top_to_bottom(self):
        for v in reversed(self.items):
            print(v, end=" ")
        print()

    def display_bottom_to_top(self):
        for v in self.items:
            print(v, end=" ")
        print()


stack = Stack(20)
for x in [10, 3, 7, 4, 8, 1]:
    stack.push(x)
stack.display_top_to_bottom()
stack.pop_bottom()
stack.display_bottom_to_top()
stack.replace_all(4, 99)
stack.display_top_to_bottom()
