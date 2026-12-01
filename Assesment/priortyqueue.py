class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority   # 1: Critical, 2: Serious, 3: Normal
        self.next = None


class HospitalPriorityQueue:
    def __init__(self):
        self.front = None
        self.labels = {1: "Critical", 2: "Serious", 3: "Normal"}

    # 1. Add Patient (insert in priority order)
    def enqueue(self, pid, name, priority):
        if priority not in self.labels:
            print("Invalid priority! Use 1 (Critical), 2 (Serious), or 3 (Normal).")
            return

        new_node = Node(pid, name, priority)

        # Insert at front if queue is empty or new patient has higher priority (smaller number)
        if self.front is None or priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
        else:
            # Traverse past higher or equal priority nodes (keeps FIFO for same priority)
            curr = self.front
            while curr.next is not None and curr.next.priority <= priority:
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node

        print(f"Added: {name} (ID: {pid}, Priority: {self.labels[priority]})")

    # 2. Display the next patient to be treated
    def display_next(self):
        if self.front is None:
            print("No waiting patients.")
            return
        p = self.front
        print(f"Next to Treat -> ID: {p.pid}, Name: {p.name}, Priority: {self.labels[p.priority]}")

    # 3. Remove a patient from the queue after treatment
    def dequeue(self):
        if self.front is None:
            print("Queue Underflow: No patients to treat.")
            return None
        treated = self.front
        self.front = self.front.next
        print(f"Treated & Removed -> ID: {treated.pid}, Name: {treated.name} ({self.labels[treated.priority]})")
        return treated

    # 4. Display all waiting patients in priority order
    def display_all(self):
        if self.front is None:
            print("No waiting patients.")
            return
        print("\n--- Waiting Patients (Priority Order) ---")
        curr = self.front
        while curr is not None:
            print(f"Priority: {curr.priority} ({self.labels[curr.priority]}) | ID: {curr.pid} | Name: {curr.name}")
            curr = curr.next


# Example Usage
hq = HospitalPriorityQueue()
hq.enqueue(1, "Amit", 3)      # Normal
hq.enqueue(2, "Neha", 1)      # Critical
hq.enqueue(3, "Rohan", 2)     # Serious
hq.enqueue(4, "Priya", 1)     # Critical (treated after Neha)

hq.display_all()
hq.display_next()
hq.dequeue()
hq.display_all()