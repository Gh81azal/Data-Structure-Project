class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, value):
        node = Node(value)
        node.next = self.head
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

    def insert_after(self, target, value):
        temp = self.head
        while temp:
            if temp.value == target:
                node = Node(value)
                node.next = temp.next
                temp.next = node
                return
            temp = temp.next
        print(f"{target} not found")

    def insert_before(self, target, value):
        if not self.head:
            print("List is empty")
            return
        if self.head.value == target:
            self.insert_front(value)
            return
        temp = self.head
        while temp.next:
            if temp.next.value == target:
                node = Node(value)
                node.next = temp.next
                temp.next = node
                return
            temp = temp.next
        print(f"{target} not found")

    def remove_first(self):
        if not self.head:
            print("List is empty")
            return
        removed = self.head
        self.head = self.head.next
        return removed

    def remove_last(self):
        if not self.head:
            print("List is empty")
            return
        if not self.head.next:
            removed = self.head
            self.head = None
            return removed
        temp = self.head
        while temp.next.next:
            temp = temp.next
        removed = temp.next
        temp.next = None
        return removed

    def remove_value(self, value):
        if not self.head:
            print("List is empty")
            return
        if self.head.value == value:
            removed = self.head
            self.head = self.head.next
            return removed
        temp = self.head
        while temp.next:
            if temp.next.value == value:
                removed = temp.next
                temp.next = temp.next.next
                return removed
            temp = temp.next
        print(f"{value} not found")

    def print_list(self):
        temp = self.head
        while temp:
            print(temp.value, end=" -> ")
            temp = temp.next
        print("None")



lst = LinkedList()
lst.insert_front(10)
lst.insert_front(5)
lst.insert_end(20)
lst.insert_end(30)
lst.print_list()
lst.insert_after(10, 15)
lst.print_list()
lst.insert_before(20, 18)
lst.print_list()
lst.remove_first()
lst.print_list()
lst.remove_last()
lst.print_list()
lst.remove_value(15)
lst.print_list()
