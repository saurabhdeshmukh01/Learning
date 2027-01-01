class OrderNode:
    def __init__(self, order_id, customer_name, item_name):
        self.order_id = order_id
        self.customer_name = customer_name
        self.item_name = item_name
        self.next = None


class CafeOrderQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def place_order(self, order_id, customer_name, item_name):
        new_order = OrderNode(order_id, customer_name, item_name)
        if self.rear is None:
            self.front = new_order
            self.rear = new_order
        else:
            self.rear.next = new_order
            self.rear = new_order
        print(f"Order received: #{order_id} - {item_name} for {customer_name}")

    def serve_order(self):
        if self.front is None:
            print("No pending orders to serve.")
            return None

        completed_order = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        print(f"Order served: #{completed_order.order_id} - {completed_order.item_name} ({completed_order.customer_name})")
        return completed_order

    def view_next_order(self):
        if self.front is None:
            print("Order queue is empty.")
            return None
        print(f"Preparing next: [#{self.front.order_id} | {self.front.item_name} for {self.front.customer_name}]")
        return self.front

    def display_pending_orders(self):
        if self.front is None:
            print("No pending orders in the queue.")
            return

        print("Next to Serve (Front) -> Latest Order (Rear):")
        current_order = self.front
        while current_order is not None:
            print(f"[#{current_order.order_id} | {current_order.customer_name}: {current_order.item_name}]", end=" -> " if current_order.next else "\n")
            current_order = current_order.next

    def count_pending_orders(self):
        pending_count = 0
        current_order = self.front
        while current_order is not None:
            pending_count += 1
            current_order = current_order.next
        return pending_count


if __name__ == "__main__":
    cafe_queue = CafeOrderQueue()

    cafe_queue.place_order("ORD-11", "Aarav", "Cold Coffee")
    cafe_queue.place_order("ORD-12", "Meera", "Veg Club Sandwich")
    cafe_queue.place_order("ORD-13", "Kabir", "Espresso")
    cafe_queue.place_order("ORD-14", "Ananya", "Blueberry Muffin")

    print()
    cafe_queue.display_pending_orders()
    print(f"Total pending orders: {cafe_queue.count_pending_orders()}\n")

    cafe_queue.view_next_order()
    cafe_queue.serve_order()
    cafe_queue.serve_order()

    print()
    cafe_queue.display_pending_orders()
    print(f"Total pending orders: {cafe_queue.count_pending_orders()}")