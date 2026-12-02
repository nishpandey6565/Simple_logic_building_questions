# basic stack operations using queue
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isEmpty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        temp=self.top
        if self.isEmpty:
            print("stack is empty")
        else:
            print("poped element:",temp.data)
            self.top.next=self.top
            temp=None

    def reverse(self):
        temp=self.top
        while temp:
            st1.push(Node(temp.data))
            temp=temp.next

    def print(self):
        temp=self.top
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

st=Stack()
st1=Stack()
st.push(Node(10))
st.push(Node(20))
st.push(Node(30))
st.push(Node(40))
st.pop()
print("Stack elements:")
st.print()
print("reversed elements:")
st.reverse()
st1.print()