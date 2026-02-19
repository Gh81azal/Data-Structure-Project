class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DCLinkedList:
    def __init__(self):
        self.head = None
    # درج در ابتدا    
    def add_first(self,data):
        n = DNode(data)
        if self.head is None:
            self.head = n
            n.next = n
            n.prev = n
            return
        else:
            tail = self.head.prev
            n.next = self.head
            n.prev = tail
            self.head.prev = n
            tail.next = n
            self.head = n
            return
        
    # درج در انتها    
    def add_last(self, data):
        n = DNode(data)
        if self.head is None:
            self.head = n
            n.next = n
            n.prev = n
            return
        else:
            tail = self.head.prev
            n.next = self.head
            n.prev = tail
            self.head.prev = n
            tail.next = n
        
    # درج بعد از مقدار خاص            
    def insert_after_x(self , x, data):
        if self.head is None:
            print("empty")
            return
        else:
            n = DNode(data)
            temp = self.head
            tail = self.head.prev
            while True:
                if temp.data == x:
                   if temp != tail:
                       n.next = temp.next
                       n.prev = temp
                       temp.next.prev = n
                       temp.next = n
                       return
                   else:
                        n.next = self.head
                        n.prev =  tail
                        self.head.prev = n
                        tail.next = n
                        return   
                temp = temp.next
                if temp == self.head:
                    break
            print("Not Found")
            
    # درج قبل از مقدار خاص        
    def insert_before(self , x , data):
        n = DNode(data)
        if self.head is None:
            print("empty")
            return
        elif self.head.data == x:
            tail = self.head.prev
            n.prev = tail
            n.next = self.head
            tail.next = n
            self.head.prev = n
            self.head = n
            return
        else:
            temp = self.head.next
            while True:
                if temp.data == x:
                    n.prev = temp.prev
                    n.next = temp
                    temp.prev.next = n
                    temp.prev = n
                    return
                temp = temp.next
                if temp == self.head :
                    break
            print("Not Found")
            
    # حذف گره اول        
    def del_first(self):
        if self.head is None:
            print("empty")
            return
        elif self.head.next == self.head:
            self.head = None
            return
        else: 
            tail = self.head.prev
            tail.next = self.head.next
            self.head.next.prev = tail
            self.head = self.head.next
            return
        
   # حذف آخرین گره     
    def last_del(self):
        if self.head is None:
            print("empty")
            return
        elif self.head.next == self.head:
            self.head = None
            return
        else:
            tail = self.head.prev
            tail.prev.next = self.head
            self.head.prev = tail.prev
            return
        
    # حذف گره بعد از داده   
    def del_after(self, x):
        if self.head is None:
            print("empty")
            return
        else:
            temp = self.head
            while True:
                if temp.data == x:
                    d = temp.next
                    if d == temp :
                        self.head = None
                        return
                    if d == self.head:
                        self.head = self.head.next
                    temp.next = d.next
                    d.next.prev = temp
                    del d
                    return
                temp = temp.next
                if temp == self.head:
                    break
            print("Not found")
            

    #حذف گره قبل از مقدار خاص
    def del_before(self, x):
        if self.head is None:
            print("empty")
            return
        elif self.head.data == x:
            if self.head.next == self.head:
                self.head = None
                return
            else:
                tail=self.head.prev
                new_tail = tail.prev
                new_tail.next = self.head
                self.head.prev = new_tail
                del tail
                return
        else:
            temp = self.head
            while True:
                if temp.data == x:
                    d = temp.prev
                    d.prev.next = temp
                    temp.prev = d.prev
                    del d
                    return
                temp = temp.next
                if temp == self.head:
                    break
            print("Not Found")
        
    
    # حذف گره با مقدار مشخص
    def delete_node(self, x):
        if self.head is None:
            print("empty")
            return
        temp = self.head
        while True:
            if temp.data == x:
                if temp.next == temp:
                    self.head = None
                else:
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev
                    if temp == self.head:
                        self.head = temp.next
                del temp
                return
            temp = temp.next
            if temp == self.head:
                break
        print(" not found")

    # print
    def display(self):
        if self.head is None:
            print("empty")
            return
        result = []
        temp = self.head
        while True:
            result.append(temp.data)
            temp = temp.next
            if temp == self.head:
                break
        print( result)


if __name__ == "__main__":
    clist = DCLinkedList()

    # درج چند گره
    clist.add_first(10)
    clist.add_last(20)
    clist.add_last(30)
    clist.add_first(5)
    print("Initial list:", end=" ")
    clist.display()  # [5, 10, 20, 30]

    # درج بعد و قبل
    clist.insert_after_x(10, 15)
    clist.insert_before(30, 25)
    print("After insertions:", end=" ")
    clist.display()  # [5, 10, 15, 20, 25, 30]

    # حذف‌ها
    clist.del_first()
    clist.last_del()
    clist.del_after(15)
    clist.del_before(25)
    clist.delete_node(20)
    print("After deletions:", end=" ")
    clist.display()  # [10, 25]
