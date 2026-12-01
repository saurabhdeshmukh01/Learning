class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class ll:
    def __init__(self):
        self.head = None

    def traversal(self):
        curr = self.head  # Use a temp pointer instead of self.head
        while curr is not None:
            print(f"[{curr.data}]", end=" --> ")
            curr = curr.next
        print("None")

    def insertB(self, new):
        new.next = self.head
        self.head = new
        self.traversal()
    def insertp(self,pos,new):
        curr = self.head
        for i in range(pos - 1):
            curr = curr.next
        new.next = curr.next
        curr.next = new
        self.traversal()
    def insertE(self, new):
        if self.head is None:
            self.head = new
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = new
        self.traversal()

    def del_B(self):
        self.head = self.head.next
        self.traversal()

    def del_E(self):
        curr = self.head
        while curr.next.next != None:
            curr = curr.next
        curr.next = curr.next.next
        self.traversal()
    def del_P(self,pos):
        curr = self.head
        for i in range(pos - 1):
            curr = curr.next
        curr.next = curr.next.next
        self.traversal()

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

l1 = ll()
l1.head = n1
l1.traversal()
# l1.insertB(n6)  # Correct way to call insertB
l1.insertE(n6)
n7 = Node(25)
l1.insertp(2,n7)
l1.del_B()
l1.del_E()
l1.del_P(2)