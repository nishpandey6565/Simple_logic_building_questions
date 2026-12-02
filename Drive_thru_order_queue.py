"""
Trial Question 3: Queue - Drive-Thru Order Queue (50 Marks)
-----------------------------------------------------------
Implement a FIFO Queue (using collections.deque) for a restaurant drive-thru.
Each order stores: Order ID, Customer Name, and Item.
Required Operations:
1. place_order(order_id, customer, item) - Enqueue a new order at the rear.
2. serve_order() - Dequeue the front order (handle empty queue boundary).
3. peek_next() - View the next order to be served without removing it.
4. cancel_order(order_id) - Remove a specific order by ID if still waiting.
5. count_orders() - Return the number of pending orders.
6. display_queue() - Display all pending orders from front to rear.
"""
from collections import deque

class DriveThruQueue:

    def __init__(self):
        self.queue = deque()

    # 1. Place Order (Enqueue)
    def place_order(self, order_id, customer, item):
        order = {
            "Order ID": order_id,
            "Customer": customer,
            "Item": item
        }

        self.queue.append(order)
        print("Order placed successfully!")

    # 2. Serve Order (Dequeue)
    def serve_order(self):
        if len(self.queue) == 0:
            print("No pending orders!")
        else:
            order = self.queue.popleft()
            print("Order served:", order)

    # 3. Peek Next Order
    def peek_next(self):
        if len(self.queue) == 0:
            print("No pending orders!")
        else:
            print("Next order:", self.queue[0])

    # 4. Cancel Order
    def cancel_order(self, order_id):
        for order in self.queue:
            if order["Order ID"] == order_id:
                self.queue.remove(order)
                print("Order cancelled successfully!")
                return

        print("Order ID not found!")

    # 5. Count Orders
    def count_orders(self):
        print("Pending orders:", len(self.queue))

    # 6. Display Queue
    def display_queue(self):
        if len(self.queue) == 0:
            print("Queue is empty!")
        else:
            print("Pending Orders (Front to Rear):")

            for order in self.queue:
                print(order)


# Main Program
dq = DriveThruQueue()

while True:
    print("\n----- DRIVE THRU ORDER SYSTEM -----")
    print("1. Place Order")
    print("2. Serve Order")
    print("3. Peek Next Order")
    print("4. Cancel Order")
    print("5. Count Orders")
    print("6. Display Queue")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        order_id = int(input("Enter Order ID: "))
        customer = input("Enter Customer Name: ")
        item = input("Enter Item: ")

        dq.place_order(order_id, customer, item)

    elif choice == 2:
        dq.serve_order()

    elif choice == 3:
        dq.peek_next()

    elif choice == 4:
        order_id = int(input("Enter Order ID to cancel: "))
        dq.cancel_order(order_id)

    elif choice == 5:
        dq.count_orders()

    elif choice == 6:
        dq.display_queue()

    elif choice == 7:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
