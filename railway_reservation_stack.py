# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.
# Requirements:
# 1. Push a ticket ID whenever a ticket is booked.
# 2. Display all booked ticket IDs.
# 3. Cancel the most recently booked ticket.
# 4. Display the cancelled ticket ID.
# 5. Search for a particular ticket ID.
# 6. Display the total number of booked tickets.

class Railway_reservation:
    def __init__(self):
        self.stack=[]

    def ticket_booked(self):
        ticket=int(input("Enter ticket id:"))
        self.stack.append(ticket)
        print(f"Booked ticket {ticket}")

    def display_tickets(self):
        if len(self.stack) == 0:
            print("No booked tickets available")
        else:
            print("---Booked tickets---")
            for ticket in self.stack:
                print(f"Booked ticket Id: {ticket}")

    def cancel_ticket(self):
        if len(self.stack) == 0:
            print("There are no tickets to cancel")
        else:
            cancel_ticket=self.stack.pop()
            print(f"Cancel ticket {cancel_ticket}")

    def search_ticket(self,ticket_id):
        if ticket_id in self.stack:
            print(f"Found {ticket_id}")
        else:
            print("Ticket not found")

    def count_ticket(self):
        print(f"Total booked tickets are:{len(self.stack)}")


r=Railway_reservation()

while True:
    print("\n-----Railway Reservation system-------")
    print("1.Booked Tickets")
    print("2.Display booked tickets")
    print("3.Cancel a ticket")
    print("4.Search ticket")
    print("5.Display total number of tickets")
    print("6.Exit")
    choice=int(input("Enter choice(1-6):"))

    if choice == 1:
        r.ticket_booked()

    elif choice == 2:
        r.display_tickets()

    elif choice == 3:
        r.cancel_ticket()

    elif choice == 4:
        ticket_id=int(input("Enter ticket ID:"))
        r.search_ticket(ticket_id)

    elif choice == 5:
        r.count_ticket()

    elif choice == 6:
        break

    else:
        print("Invalid input")
    