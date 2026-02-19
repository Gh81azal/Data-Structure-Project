class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def insert_rear(self, data):
        n = Node(data)
        if self.is_empty():
            self.head = self.tail = n
        else:
            self.tail.next = n
            n.prev = self.tail
            self.tail = n

    def insert_front(self, data):
        n = Node(data)
        if self.is_empty():
            self.head = self.tail = n
        else:
            n.next = self.head
            self.head.prev = n
            self.head = n

    def delete_front(self):
        if self.is_empty():
            return None
        d = self.head.data
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        return d

    def delete_rear(self):
        if self.is_empty():
            return None
        d = self.tail.data
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        return d


class CircularQueue:
    def __init__(self):
        self.list = DoublyLinkedList()
        self.front = None
        self.rear = None

    def _make_circular(self):
        if self.front and self.rear:
            self.rear.next = self.front
            self.front.prev = self.rear

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        self.list.insert_rear(data)
        self.front = self.list.head
        self.rear = self.list.tail
        self._make_circular()

    def enqueue_front(self, data):
        self.list.insert_front(data)
        self.front = self.list.head
        self.rear = self.list.tail
        self._make_circular()

    def dequeue(self):
        if self.is_empty():
            return None
        d = self.list.delete_front()
        self.front = self.list.head
        self.rear = self.list.tail
        if not self.is_empty():
            self._make_circular()
        return d

    def dequeue_rear(self):
        if self.is_empty():
            return None
        d = self.list.delete_rear()
        self.front = self.list.head
        self.rear = self.list.tail
        if not self.is_empty():
            self._make_circular()
        return d

    def insert_middle(self, data):
        if self.is_empty():
            self.enqueue(data)
            return

        n = Node(data)
        size = self.size()
        mid = size // 2

        temp = self.front
        for _ in range(mid - 1):
            temp = temp.next

        n.next = temp.next
        n.prev = temp
        temp.next.prev = n
        temp.next = n

        if temp == self.rear:
            self.rear = n

        self._make_circular()

    def show_middle(self):
        if self.is_empty():
            return None

        slow = self.front
        fast = self.front

        while fast.next != self.front and fast.next.next != self.front:
            slow = slow.next
            fast = fast.next.next

        return slow.data

    def show_valid(self):
        if self.is_empty():
            print("Queue is empty but valid")
            return

        if self.front.prev == self.rear and self.rear.next == self.front:
            print("Queue is VALID (circular)")
        else:
            print("Queue is NOT valid")

    def sum_even_odd_total(self):
        if self.is_empty():
            print("Queue is empty")
            return

        sum_even = 0
        sum_odd = 0

        temp = self.front
        while True:
            if temp.data % 2 == 0:
                sum_even += temp.data
            else:
                sum_odd += temp.data

            temp = temp.next
            if temp == self.front:
                break

        total = sum_even + sum_odd
        print("Sum of even + sum of odd =", total)

    def peek(self):
        return self.front.data if self.front else None

    def peek_rear(self):
        return self.rear.data if self.rear else None

    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        temp = self.front
        while True:
            print(temp.data, end=" ")
            temp = temp.next
            if temp == self.front:
                break
        print()

    def reverse_display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        temp = self.rear
        while True:
            print(temp.data, end=" ")
            temp = temp.prev
            if temp == self.rear:
                break
        print()

    def size(self):
        if self.is_empty():
            return 0
        count = 1
        temp = self.front.next
        while temp != self.front:
            count += 1
            temp = temp.next
        return count

    def search(self, data):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.data == data:
                return True
            temp = temp.next
            if temp == self.front:
                break
        return False

    def count(self, data):
        if self.is_empty():
            return 0
        c = 0
        temp = self.front
        while True:
            if temp.data == data:
                c += 1
            temp = temp.next
            if temp == self.front:
                break
        return c

    def remove(self, data):
        if self.is_empty():
            return None
        temp = self.front
        while True:
            if temp.data == data:
                if temp == self.front:
                    return self.dequeue()
                if temp == self.rear:
                    return self.dequeue_rear()
                temp.prev.next = temp.next
                temp.next.prev = temp.prev
                self._make_circular()
                return temp.data
            temp = temp.next
            if temp == self.front:
                break
        return None

    def clear(self):
        self.list.head = self.list.tail = None
        self.front = self.rear = None


cq = CircularQueue()

cq.enqueue(1)
cq.enqueue(2)
cq.enqueue(3)
cq.enqueue(4)
cq.enqueue(5)

print("نمایش صف:")
cq.display()

print("نمایش وسط صف:")
print(cq.show_middle())

print("اعتبار حلقوی صف:")
cq.show_valid()

print("جمع زوج و فرد:")
cq.sum_even_odd_total()
