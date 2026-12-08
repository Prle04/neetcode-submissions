class Node:
    def __init__(self,value, next = None):
        self.value = value
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def get(self, index: int) -> int:
        if index >= self.size or index < 0:
            return -1
        pom = self.head
        for _ in range(index):
            pom = pom.next
        return pom.value
        
    def insertHead(self, val: int) -> None:
        self.head = Node(val,self.head)
        if not self.size:
            self.tail = self.head
        self.size += 1
        
    def insertTail(self, val: int) -> None:
        if not self.size:
            self.head = self.tail = Node(val)
        else:
            self.tail.next = Node(val)
            self.tail = self.tail.next
        self.size += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.size:
            return False

        if index == 0:
            self.head = self.head.next
            if self.head is None:   
                self.tail = None
        else:
            pom = self.head
            for _ in range(index - 1):    
                pom = pom.next
            pom.next = pom.next.next
            if pom.next is None:      
                self.tail = pom

        self.size -= 1
        return True
        

    def getValues(self) -> List[int]:
        elements = []
        pom = self.head

        for _ in range(self.size):
            elements.append(pom.value)
            pom = pom.next
            
        return elements
        
