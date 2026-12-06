
class CircularQueue:

    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity

        self.front = 0
        self.rear = -1
        self.count = 0

    def enqueue(self, item):

        if self.count == self.capacity:
            print(item, "Cannot be added. Queue is FULL!")
            return

        self.rear = (self.rear + 1) % self.capacity

        self.queue[self.rear] = item
        self.count += 1

        print(item, "Added successfully.")

    def dequeue(self):

        if self.count == 0:
            print("Queue is EMPTY!")
            return None

        item = self.queue[self.front]

        self.queue[self.front] = None

        self.front = (self.front + 1) % self.capacity

        self.count -= 1

        print(item, "Removed successfully.")

        return item

    def display(self):

        print("List:", self.queue)
        print("Front:", self.front)
        print("Rear:", self.rear)
        print("Count:", self.count)
        print("------------------------")


# Testing Circular Queue
cq = CircularQueue(5)

print("\nSTAGE 1: Adding 5 Items")

for item in ["A", "B", "C", "D", "E"]:
    cq.enqueue(item)

cq.display()


print("\nSTAGE 2: Adding 6th Item")

cq.enqueue("F")

cq.display()


print("\nSTAGE 3: Removing 3 Items")

for i in range(3):
    cq.dequeue()

cq.display()


print("\nSTAGE 4: Adding 3 New Items")

for item in ["F", "G", "H"]:
    cq.enqueue(item)

cq.display()
