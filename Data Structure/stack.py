class Stack:
    def __init__(self):
        self.queue = []
    
    def push(self, val):
        self.queue.insert(0,val)

    def pop(self):
        head = self.queue[0]
        self.queue = self.queue[1:]
        return head
    
q = Stack()

q.push(1)
q.push(2)
q.push(3)
print(q.pop())
print(q.pop())
q.push(4)
print(q.pop())