class Node:
    def __init__(self,value):
        self.value = value
        self.next = None  # 下一个节点；None表示后面没有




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






class LinkedList:
    def __init__(self):
        self.head = None
        
    def append(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return

        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def __str__(self):
        if self.head is None:
            return "空链表"

        parts = []
        cur = self.head
        while cur:
            parts.append(str(cur.value))
            cur = cur.next
        return "->".join(parts) + "-> None"

    def __len__(self):
        count = 0 
        cur = self.head
        while cur:
            count +=1
            cur = cur.next
        return count

    def __eq__(self,other):
        if not isinstance(other,LinkedList):
            return NotImplemented
        a,b = self.head,other.head
        while a and b:
            if a.value != b.value:
                return False
            a, b = a.next, b.next
        return a is None and b is None



l1 = LinkedList()
for x in [1, 2, 3]:
    l1.append(x)
print(l1)              # 1 -> 2 -> 3 -> None
print(len(l1))         # 3

l2 = LinkedList()
for x in [1, 2, 3]:
    l2.append(x)
print(l1 == l2)        # True

l2.append(4)
print(l1 == l2)        # False




