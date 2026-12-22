class LinkedList:
    class Node:
        def __init__(self, val: int, next: 'Node' = None):
            self.val = val
            self.next: Node = None

    def __init__(self):
        self.head: Node = None
        self.tail: Node = None
    
    def get(self, index: int) -> int:
        i = 0
        curr = self.head

        while curr != None:
            if i == index:
                return curr.val
            curr = curr.next
            i+=1
        
        return -1


    def insertHead(self, val: int) -> None:
        new_node = self.Node(val)
        new_node.next = self.head
        self.head = new_node

        if self.tail is None:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        new_node = self.Node(val)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove(self, index: int) -> bool:
        if self.head is None:
            return False
        if index == 0:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        prev: Node = None 
        curr = self.head
        i = 0

        while curr != None:
            if i == index:
                prev.next = curr.next
                if curr.next is None:
                    self.tail = prev
                return True

            prev = curr
            curr = curr.next
            i+=1

        return False
        

    def getValues(self) -> List[int]:
        res = []
        curr = self.head

        while curr != None:
            res.append(curr.val)
            curr = curr.next

        return res

