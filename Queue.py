# Case Study: Hospital Patient Management System
# A hospital maintains a queue of patients waiting for consultation. Patients are treated in First In First Out (FIFO) order.

# The hospital wants a Python program to manage patient records using a Queue.

# Requirements:
# 1. Create an empty queue to store patient names.
# 2. Add three patients: Rahul, Priya and Amit.
# 3. Implement an enqueue() function to add a patient.
# 4. Implement a dequeue() function to remove the first patient.
# 5. Implement a display() function to display all waiting patients.
# 6. Display the next patient waiting for consultation.

queue=[]

def enqueue(patient):
    queue.append(patient)
    print(patient,"added to the queue")

def dequeue():
    if len(queue)<0:
        print("Queue is empty")
    else:
        print("Removed:",queue.pop(0))

def display():
    print("Waiting paitents:",queue)

enqueue("Rahul")
enqueue("Priya")
enqueue("Amit")

display()

dequeue()

display()
    
        