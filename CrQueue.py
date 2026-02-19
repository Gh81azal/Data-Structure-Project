class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class Dlinkedlise:
    def __init__(self):
        self.head = None

    def add_first(self, data):
        n = Node(data)
        if self.head is None:
            self.head = n
            n.next = n
            n.prev = n
        else:
            tail = self.head.prev
            n.next = self.head
            n.prev = tail
            tail.next = n
            self.head.prev = n
            self.head = n


class CrQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        n = Node(data)
        if self.front is None:
            self.front = n
            self.rear = n
            n.next = n
            n.prev = n
        else:
            n.prev = self.rear
            n.next = self.front
            self.rear.next = n
            self.front.prev = n
            self.rear = n

    def dequeue(self):
        if self.front is None:
            return None

        value = self.front.data

        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.rear.next = self.front.next
            self.front.next.prev = self.rear
            self.front = self.front.next

        return value

    def display(self):
        if self.front is None:
            print("empty")
            return

        p = self.front
        while True:
            print(p.data, end=" ")
            p = p.next
            if p == self.front:
                break
        print()

    def is_empty(self):
        return self.front is None

    def size(self):
        if self.front is None:
            return 0

        count = 1
        temp = self.front.next
        while temp != self.front:
            count += 1
            temp = temp.next

        return count

    def peek(self):
        if self.front is None:
            print("empty")
            return None
        return self.front.data


cq = CrQueue()
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)

cq.display()
print("Size:", cq.size())
print("Peek:", cq.peek())
print("Dequeue:", cq.dequeue())
cq.display()
