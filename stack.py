# Case Study: Browser History Management
# A web browser maintains a history of visited websites. When a user visits a new website, it is added to the history.

# The browser uses the Stack (LIFO – Last In, First Out) principle to manage its history.

# Suppose the user visits:
# - google.com
# - youtube.com
# - github.com
# Requirements
# 1. Create an empty stack.
# 2. Implement a visit() function to add a website.
# 3. Implement a back() function to remove the most recently visited website.
# 4. Implement a display() function to display browsing history.
# 5. Implement a current_page() function to display the current website.
# 6. Handle the condition when the stack is empty.

stack=[]

def visit(website):
    stack.append(website)

def back():
    if len(stack) == 0:
        print("Stack underflow")
    else:
        stack.pop()

def display():
    print("Browsing history:",stack)

def current_page():
    if len(stack)==0:
        print("No page visited")
    else:
        print("Current visited page:",stack[-1])

visit("google.com")
visit("youtube.com")
visit("github.com")

display()

back()

display()

current_page()

