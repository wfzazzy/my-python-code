from day03_stack import Stack
class LimitedStack(Stack):        # (父类) 写在括号里
    def __init__(self, capacity):
        super().__init__()        # 先让父类做完它那一半
        self.capacity = capacity

    def is_full(self):
        return len(self.items) >= self.capacity

    def push(self, x):
        if self.is_full():
            print("栈满了，放不进去")
            return
        super().push(x)           # 没满，交给父类的 push



s = Stack()
s.push(1); s.push(2)
print(s.top)       # 2      ← 没有括号
