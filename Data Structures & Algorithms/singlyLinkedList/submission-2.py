class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None
    
    def get(self, index: int) -> int:
        h = self.head
        c = 0
        while h != None:
           if c == index:
               return h.val
           c += 1
           h = h.next
        return -1
        

    def insertHead(self, val: int) -> None:
        n = Node(val)
        n.next = self.head
        self.head = n


    def insertTail(self, val: int) -> None:
        n = Node(val)
        h = self.head

        if self.head == None:
            self.head = n
        else:
            while h.next != None:
                h = h.next
            h.next = n

    def remove(self, index: int) -> bool:
        n = self.head
        if index == 0:
            if self.head != None:
                self.head = self.head.next
                return True
            return False
        count = 1
        while n.next != None:
            if count == index:
                n.next = n.next.next
                return True
            n = n.next
            count += 1
        return False
        
    def getValues(self) -> List[int]:
        n = self.head
        l = []
        while n != None:
            l.append(n.val)
            n = n.next
        return l
