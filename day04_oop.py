class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if len(self.items) == 0:
            return None       
        return self.items.pop()
           
    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]
            
#测试
print("LIFO: ")
a = Stack()
a.push(1)
a.push(2)
a.push(3)
print(a.pop(), end=" ")
print(a.pop(), end=" ")
print(a.pop(), end=" ")
print("空栈再 pop:",a.pop())





class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, x):
        self.items.append(x)

    def dequeue(self):
        if not self.items:
           return None
        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


q = Queue()
print("刚建好，空吗:", q.is_empty())        # True
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print("出队:", q.dequeue(), q.dequeue(), q.dequeue())   # 1 2 3
print("空队再出:", q.dequeue())                        # 不崩
print("空吗:", q.is_empty())                          # True
    
