
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        new_node = Node(data)

        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front is None:
            print("Queue is empty!")
            return None

        data = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return data

    # Method 1: Size
    def size(self):
        count = 0
        current = self.front

        while current is not None:
            count += 1
            current = current.next

        return count

    # Method 2: Peek
    def peek(self):
        if self.front is None:
            return None

        return self.front.data

    # Method 3: Clear
    def clear(self):
        self.front = None
        self.rear = None


# Testing LinkedQueue
q = LinkedQueue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Queue Size:", q.size())
print("Front Element:", q.peek())

print("Removed:", q.dequeue())

print("Queue Size After Dequeue:", q.size())

q.clear()

print("Queue Size After Clear:", q.size())
print("Peek After Clear:", q.peek())
