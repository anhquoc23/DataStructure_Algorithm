from ..utils.util import rand_int as rand

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SingleLinkedList:
    def __init__(self):
        self.head = None
    
    def created_node(self, value):
        node = Node(value)
        node.next = None
        return node
    
    def append(self, value):
        new_node = self.created_node(value)
        
        if self.head is None:
            self.head = new_node
            return
        
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = new_node
    
    def display(self):
        p = self.head
        while p is not None:
            print(p.data, end=" -> ")
            p = p.next
        print("None")
        
        
if __name__ == "__main__":
    sll = SingleLinkedList()
    size = 10
    i = 0;
    while i < size:
        sll.append(rand(10, 100))
        i += 1
    sll.display()