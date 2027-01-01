class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class cll:
    def __init__(self):
        self.head = None

    def trav(self):
        curr = self.head
        while True:
            print(f"[{curr.data}]", end=" --> ")
            curr = curr.next
            if curr == self.head:
                break
        print("Head")
    def inb(self,new):
        new.next = self.head
        self.head = new
        self.trav()

        


n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)
n5 = Node(50)
n6 = Node(5)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5
n5.next = n1

c = cll()
c.head = n1
c.trav()
c.inb(n6)
