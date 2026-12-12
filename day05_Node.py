class Node:
    def __init__(self,value):
        self.value = value
        self.next = None  # 下一个节点；None表示后面没有

a = Node(1)
b = Node(2)
c = Node(3)

a.next = b
b.next = c

print(a.next.value)
print(a.next.next.value)
print(c.next)





class LinkedList:
    def __init__(self):
        self.head = None
        
        

    def append(self,value):
        if self.head is None:
            self.head = Node(value)
            return None

        else:
            snake = self.head
            while snake.next is not None:
                snake = snake.next
            snake.next = Node(value)



    def push_front(self,value):
        new = Node(value)
        new.next = self.head
        self.head = new



    def print_all(self):
        cur = self.head
        while cur:
            print(cur.value, end=" -> ")
            cur = cur.next
        print("None")


    def size(self):
        cur = self.head
        count = 0
        while cur is not None:
            count += 1
            cur = cur.next   #Ck+1 = f(Ck)
        return count

ll = LinkedList()
ll.append(1); ll.append(2); ll.append(3)
ll.print_all()          # 1 -> 2 -> 3 -> None
print(ll.size())        # 3
ll.push_front(0)
ll.print_all()          # 0 -> 1 -> 2 -> 3 -> None
print(ll.size())        # 4

