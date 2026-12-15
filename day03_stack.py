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

    def __len__(self):
        return len(self.items)

    @property
    def top(self):
        if len(self.items) == 0:
            return None
        return self.items[-1]


if __name__ ==  "__main__":
    stack = []
    while True:
        cmd = input(">>>").strip()
        if cmd =="":
            continue

        parts = cmd.split()
        action = parts[0]

        if action == "push":
            if len(parts) < 2:
                print("push 后面要跟一个数，例如 push 5")
                continue
            value = int(parts[1])
            stack.append(value)
            print(f"已放入{value}")
                
        elif action == "pop":
            if len(stack) == 0:
                print("栈是空的，没东西可拿")
            else:
                val = stack.pop()
                print(f"已拿走{val}")

        elif action == "status":
            print(f"栈里现在有{stack},一共有{len(stack)}个")

        elif action == "exit":
            break

        else:
            print("不认识的命令，可用：push 5/ pop/ status/ exit")





