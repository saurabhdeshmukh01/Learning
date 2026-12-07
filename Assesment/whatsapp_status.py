class Node:
    def __init__(self, sid, text, time):
        self.sid = sid
        self.text = text
        self.time = time
        self.prev = None
        self.next = None


class StatusList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.curr = None

    def add(self, sid, text, time):
        new_node = Node(sid, text, time)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.curr = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        print(f"Added: {text}")

    def next_slide(self):
        if self.curr is None:
            print("No status")
            return

        if self.curr.next is not None:
            self.curr = self.curr.next
            print(f"Next -> {self.curr.text} ({self.curr.time})")
        else:
            print("Last status reached")

    def prev_slide(self):
        if self.curr is None:
            print("No status")
            return

        if self.curr.prev is not None:
            self.curr = self.curr.prev
            print(f"Prev <- {self.curr.text} ({self.curr.time})")
        else:
            print("Already at first status")

    def delete_curr(self):
        if self.curr is None:
            print("Nothing to delete")
            return

        temp = self.curr

        if temp.prev is not None:
            temp.prev.next = temp.next
        else:
            self.head = temp.next

        if temp.next is not None:
            temp.next.prev = temp.prev
        else:
            self.tail = temp.prev

        if temp.next is not None:
            self.curr = temp.next
        else:
            self.curr = temp.prev

        print(f"Deleted: {temp.text}")

    def display(self):
        if self.head is None:
            print("Empty")
            return

        temp = self.head
        while temp is not None:
            if temp == self.curr:
                print(f"[{temp.sid}: {temp.text} *]", end=" <-> ")
            else:
                print(f"[{temp.sid}: {temp.text}]", end=" <-> ")
            temp = temp.next
        print("None")


st = StatusList()

st.add(1, "Morning Coffee", "9:00 AM")
st.add(2, "Coding DSA", "11:30 AM")
st.add(3, "Cricket Match", "5:45 PM")

print("\nAll Status:")
st.display()

print()
st.next_slide()
st.next_slide()
st.prev_slide()

print()
st.delete_curr()
st.display()