class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, value):
        n = Node(value)
        if self.is_empty():
            self.front = self.rear = n
            n.next = n.prev = n
        else:
            n.prev = self.rear
            n.next = self.front
            self.rear.next = n
            self.front.prev = n
            self.rear = n

    def enqueue_front(self, value):
        n = Node(value)
        if self.is_empty():
            self.front = self.rear = n
            n.next = n.prev = n
        else:
            n.next = self.front
            n.prev = self.rear
            self.front.prev = n
            self.rear.next = n
            self.front = n

    def dequeue(self):
        if self.is_empty():
            return None
        value = self.front.value
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.front.prev = self.rear
            self.rear.next = self.front
        return value

    def dequeue_rear(self):
        if self.is_empty():
            return None
        value = self.rear.value
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.rear = self.rear.prev
            self.rear.next = self.front
            self.front.prev = self.rear
        return value

    def peek_front(self):
        return self.front.value if not self.is_empty() else None

    def peek_rear(self):
        return self.rear.value if not self.is_empty() else None

    def display(self):
        if self.is_empty():
            print("empty")
            return
        temp = self.front
        while True:
            print(temp.value, end=" ")
            temp = temp.next
            if temp == self.front:
                break
        print()

    def reverse_display(self):
        if self.is_empty():
            print("empty")
            return
        temp = self.rear
        while True:
            print(temp.value, end=" ")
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

    def clear(self):
        self.front = self.rear = None

    def search(self, value):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.value == value:
                return True
            temp = temp.next
            if temp == self.front:
                break
        return False

    def count(self, value):
        c = 0
        if self.is_empty():
            return c
        temp = self.front
        while True:
            if temp.value == value:
                c += 1
            temp = temp.next
            if temp == self.front:
                break
        return c

    def to_list(self):
        if self.is_empty():
            return []
        result = []
        temp = self.front
        while True:
            result.append(temp.value)
            temp = temp.next
            if temp == self.front:
                break
        return result

    def remove(self, value):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.value == value:
                if temp == self.front:
                    return self.dequeue()
                elif temp == self.rear:
                    return self.dequeue_rear()
                else:
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev
                    return value
            temp = temp.next
            if temp == self.front:
                break
        return False

    def add_after(self, target, value):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.value == target:
                n = Node(value)
                n.next = temp.next
                n.prev = temp
                temp.next.prev = n
                temp.next = n
                if temp == self.rear:
                    self.rear = n
                return True
            temp = temp.next
            if temp == self.front:
                break
        return False

    def add_before(self, target, value):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.value == target:
                n = Node(value)
                n.next = temp
                n.prev = temp.prev
                temp.prev.next = n
                temp.prev = n
                if temp == self.front:
                    self.front = n
                return True
            temp = temp.next
            if temp == self.front:
                break
        return False

    def del_after(self, target):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.value == target:
                node = temp.next
                if node == self.front:
                    return False
                if node == self.rear:
                    return self.dequeue_rear()
                temp.next = node.next
                node.next.prev = temp
                return node.value
            temp = temp.next
            if temp == self.front:
                break
        return False

    def del_before(self, target):
        if self.is_empty():
            return False
        temp = self.front
        while True:
            if temp.value == target:
                node = temp.prev
                if node == self.rear:
                    return False
                if node == self.front:
                    return self.dequeue()
                node.prev.next = temp
                temp.prev = node.prev
                return node.value
            temp = temp.next
            if temp == self.front:
                break
        return False


cq = CircularQueue()
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue_front(5)
cq.display()
cq.reverse_display()

print( cq.size())
print( cq.is_empty())
print( cq.peek_front())
print(cq.peek_rear())
print( cq.search(20))
print( cq.search(99))

cq.enqueue(20)
print( cq.count(20))
print( cq.to_list())
print(cq.remove(10))
cq.display()

cq.add_after(20, 25)
cq.add_before(30, 28)
cq.display()
