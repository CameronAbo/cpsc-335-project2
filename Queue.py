



class Queue:
    def __init__(self, size: int = 10):
        self.items = []
        self.front = 0
        self.rear = 0
        self.size = size  # Initial capacity

    def isEmpty(self):
        return self.front == self.rear

    def isFull(self):
        return self.front == self.size

    def enqueue(self, item):
        if not self.isFull():
            self.items.append(item)
            self.rear += 1
        else:
            print("Error: Queue is full.")

    def dequeue(self):
        if not self.isEmpty():
            item = self.items[self.front]
            self.front += 1
            return item
        raise IndexError("dequeue from empty queue")

    def peek(self):
        if not self.isEmpty():
            return self.items[self.front]
        raise IndexError("peek from empty queue")
    
    def __len__(self):
        return self.rear - self.front

    def __str__(self):
        result = []
        for i in range(self.front, self.rear):
            result.append(str(self.items[i]))
        return "Queue: [" + ", ".join(result) + "]"