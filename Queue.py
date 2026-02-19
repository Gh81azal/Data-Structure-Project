class SimpleQueue:
    def __init__(self, capacity):
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1
        self.capacity = capacity

    def is_empty(self):
        return self.front == -1

    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        for i in range(self.front, self.rear + 1):
            print(self.queue[i], end=" ")
        print()

    def enqueue(self, item):
        if self.rear + 1 == self.capacity:
            print("Queue is full")
            return
        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear += 1
        self.queue[self.rear] = item

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        removed = self.queue[self.front]
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front += 1
        return removed



q = SimpleQueue(5)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()          
print(q.dequeue())   
q.display()          
q.enqueue(40)
q.enqueue(50)
q.enqueue(60)        
q.display()          
