# DSA Utility Library
# Implements Stack, Queue, and Linked List

# ---------- STACK ----------
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        print("Pushed:", item)

    def pop(self):
        if not self.items:
            print("Stack is empty")
        else:
            print("Popped:", self.items.pop())

    def display(self):
        print("Stack:", self.items)


# ---------- QUEUE ----------
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)
        print("Enqueued:", item)

    def dequeue(self):
        if not self.items:
            print("Queue is empty")
        else:
            print("Dequeued:", self.items.pop(0))

    def display(self):
        print("Queue:", self.items)


# ---------- LINKED LIST ----------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print("Inserted:", data)

    def display(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Linked List:", " -> ".join(elements))


# ---------- MENU ----------
def main():
    stack = Stack()
    queue = Queue()
    linked_list = LinkedList()

    while True:
        print("\n--- DSA Utility Menu ---")
        print("1. Stack")
        print("2. Queue")
        print("3. Linked List")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            value = input("Enter value to push: ")
            stack.push(value)
            stack.display()

        elif choice == "2":
            value = input("Enter value to enqueue: ")
            queue.enqueue(value)
            queue.display()

        elif choice == "3":
            value = input("Enter value to insert: ")
            linked_list.insert(value)
            linked_list.display()

        elif choice == "4":
            print("Exiting program")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()

