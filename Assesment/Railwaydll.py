class CoachNode:
    def __init__(self, cid, ctype):
        self.cid = cid
        self.ctype = ctype
        self.prev = None
        self.next = None


class TrainDoublyLinkedList:
    def __init__(self):
        self.engine = None
        self.last_coach = None
        self.coach_count = 0

    def insert_at_beginning(self, cid, ctype):
        new_coach = CoachNode(cid, ctype)
        if self.engine is None:
            self.engine = new_coach
            self.last_coach = new_coach
        else:
            new_coach.next = self.engine
            self.engine.prev = new_coach
            self.engine = new_coach
        self.coach_count += 1

    def insert_at_end(self, cid, ctype):
        new_coach = CoachNode(cid, ctype)
        if self.engine is None:
            self.engine = new_coach
            self.last_coach = new_coach
        else:
            new_coach.prev = self.last_coach
            self.last_coach.next = new_coach
            self.last_coach = new_coach
        self.coach_count += 1

    def insert_at_position(self, position, cid, ctype):
        if position < 1 or position > self.coach_count + 1:
            print(f"Invalid position! Enter between 1 and {self.coach_count + 1}")
            return

        if position == 1:
            self.insert_at_beginning(cid, ctype)
            return

        if position == self.coach_count + 1:
            self.insert_at_end(cid, ctype)
            return

        new_coach = CoachNode(cid, ctype)
        current_coach = self.engine
        for _ in range(position - 2):
            current_coach = current_coach.next

        new_coach.next = current_coach.next
        new_coach.prev = current_coach
        current_coach.next.prev = new_coach
        current_coach.next = new_coach
        self.coach_count += 1

    def traverse_engine_to_last(self):
        if self.engine is None:
            print("Train is empty.")
            return

        print("Engine -> Last Coach:")
        current_coach = self.engine
        while current_coach is not None:
            print(f"[{current_coach.cid} | {current_coach.ctype}]", end=" <-> " if current_coach.next else "\n")
            current_coach = current_coach.next

    def traverse_last_to_engine(self):
        if self.last_coach is None:
            print("Train is empty.")
            return

        print("Last Coach -> Engine:")
        current_coach = self.last_coach
        while current_coach is not None:
            print(f"[{current_coach.cid} | {current_coach.ctype}]", end=" <-> " if current_coach.prev else "\n")
            current_coach = current_coach.prev

    def count_coaches_using_nodes(self):
        total = 0
        current_coach = self.engine
        while current_coach is not None:
            total += 1
            current_coach = current_coach.next
        return total


if __name__ == "__main__":
    train_dll = TrainDoublyLinkedList()

    train_dll.insert_at_beginning("ENG-01", "Engine")
    train_dll.insert_at_end("S1", "Sleeper")
    train_dll.insert_at_end("S2", "Sleeper")
    train_dll.insert_at_end("B1", "3AC")
    train_dll.insert_at_position(2, "GEN-01", "General")

    train_dll.traverse_engine_to_last()
    train_dll.traverse_last_to_engine()

    print(f"Total coaches (node traversal): {train_dll.count_coaches_using_nodes()}")