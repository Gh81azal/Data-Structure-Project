class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


class DoublyList:
    def __init__(self):
        self.head = None

    def insert_front(self, value):
        node = Node(value)
        if self.head:
            node.next = self.head
            self.head.prev = node
        self.head = node

    def insert_end(self, value):
        node = Node(value)
        if not self.head:
            self.head = node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = node
        node.prev = temp

    def insert_after_value(self, target, value):
        if not self.head:
            print("empty")
            return
        temp = self.head
        while temp:
            if temp.value == target:
                node = Node(value)
                node.prev = temp
                node.next = temp.next
                if temp.next:
                    temp.next.prev = node
                temp.next = node
                return
            temp = temp.next
        print("Not Found")

    def remove_front(self):
        if not self.head:
            print("empty")
            return
        self.head = self.head.next
        if self.head:
            self.head.prev = None

    def remove_end(self):
        if not self.head:
            print("empty")
            return
        if not self.head.next:
            self.head = None
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.prev.next = None

    def remove_value(self, value):
        temp = self.head
        while temp:
            if temp.value == value:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next
                if temp.next:
                    temp.next.prev = temp.prev
                return
            temp = temp.next
        print("Not Found")

    def remove_after_value(self, value):
        temp = self.head
        while temp:
            if temp.value == value:
                if temp.next:
                    node_to_remove = temp.next
                    temp.next = node_to_remove.next
                    if node_to_remove.next:
                        node_to_remove.next.prev = temp
                else:
                    print("No node after this value")
                return
            temp = temp.next
        print("Not Found")

    def print_forward(self):
        temp = self.head
        while temp:
            print(temp.value, end=" <-> ")
            temp = temp.next
        print("None")

    def print_backward(self):
        temp = self.head
        if not temp:
            print("None")
            return
        while temp.next:
            temp = temp.next
        while temp:
            print(temp.value, end=" <-> ")
            temp = temp.prev
        print("None")


dl = DoublyList()
dl.insert_front(30)
dl.insert_end(40)
dl.insert_after_value(30, 35)
dl.print_forward()

dl.remove_front()
dl.remove_end()
dl.remove_after_value(30)
dl.remove_value(30)
dl.print_forward()
