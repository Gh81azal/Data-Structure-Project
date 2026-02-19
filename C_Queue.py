class CircularQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.size = size
        self.head = -1
        self.tail = -1

    def enqueue(self, value):
        if (self.tail + 1) % self.size == self.head:
            print("full")
            return

        if self.head == -1:
            self.head = 0
            self.tail = 0
        else:
            self.tail = (self.tail + 1) % self.size

        self.data[self.tail] = value

    def dequeue(self):
        if self.head == -1:
            print("empty")
            return

        removed = self.data[self.head]

        if self.head == self.tail:
            self.head = -1
            self.tail = -1
        else:
            self.head = (self.head + 1) % self.size

        return removed

    def isEmpty(self):
        return self.head == -1

    def isFull(self):
        return (self.tail + 1) % self.size == self.head

    def find(self, value):
        if self.isEmpty():
            return

        i = self.head
        while True:
            if self.data[i] == value:
                return i
            if i == self.tail:
                break
            i = (i + 1) % self.size

    def show(self):
        if self.isEmpty():
            print("empty")
            return

        i = self.head
        while True:
            print(self.data[i], end=" ")
            if i == self.tail:
                break
            i = (i + 1) % self.size
        print()

    def replace(self, old, new):
        if self.isEmpty():
            print("empty")
            return

        i = self.head
        while True:
            if self.data[i] == old:
                self.data[i] = new
            if i == self.tail:
                break
            i = (i + 1) % self.size


q = CircularQueue(5)
q.enqueue(10)
q.enqueue(20)
q.show()
print(q.dequeue())
q.replace(20, 99)
q.show()
print(q.find(99))
