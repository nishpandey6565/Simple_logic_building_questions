# Develop a Python program to manage patients in a hospital using a Priority Queue
# Requirements:
# 1.	Accept patient ID, patient name and priority
# 2.	Priority 1 represents Critical, 2 represents Serious and 3 represents Normal
# 3.	Patients with higher priority must be treated first
# Write following functions
# 1.	Add Patient (enqueue)
# 2.	Display the next patient to be treated. (display_next)
# 3.	Remove a patient from the queue after treatment. (dequeue)
# 4.	Display all waiting patients in priority order(display_all)


class Priority_queue:
    def __init__(self):
        self.queue=[]

    def enqueue(self,id,name,priority):
        if int(priority) not in (1,2,3):
            print("Invalid priority")
            return
        else:
            process=(id,name,priority)
            self.queue.append(process)
            self.queue.sort(key=lambda patient: patient[2])

    def dequeue(self):
        if len(self.queue) == 0:
            print("No patients to treat\n")
        else:
            process=self.queue.pop(0)
            print("Treating patient:", process)

    def display_all(self):
        if len(self.queue) == 0:
            print("No patients to treat")
        else:
            print("---Patient in list---")
            for patient in self.queue:
                print(patient)

    def display_next(self):
        if len(self.queue) == 0:
            print("No patients to treat")
        else:
            print(self.queue[0])

pq=Priority_queue()

while True:
    print("1.Add Patient")
    print("2.Treat a Patient and remove from queue")
    print("3.Display next patient to treat")
    print("4.Display all patient")
    print("5.Exit")

    choice=int(input("Enter choice between 1-5:"))

    if choice == 1:
        id=input("Enter patient id: ")
        name=input("Enter patient name: ")
        priority=input("Enter priority: ")

        pq.enqueue(id,name,priority)

    elif choice == 2:
        pq.dequeue()

    elif choice == 3:
        pq.display_next()

    elif choice == 4:
        pq.display_all()

    elif choice == 5:
        break

    else:
        print("Invalid choice\n")