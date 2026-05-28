

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length=1

    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append(self, value):
        # Edge case: no existing Node
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True
    
    def pop(self):
        # Edge case: no existing node
        if self.head is None:
            print("Nothing to pop")
        # Edge case: only one existing node
        elif self.head == self.tail:
            self.head = None
            self.tail = None
            self.length -=1
        else:
            temp = self.head
            while temp.next is not self.tail:
                temp = temp.next
            
            self.tail = temp
            self.tail.next = None
            self.length -=1

    def prepend(self, value):
        new_node = Node(value)
        self.length += 1
        # Edge case
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
            
        else:
            temp = self.head
            self.head = new_node
            self.head.next = temp




my_ll = LinkedList(1)

my_ll.print_list()

my_ll.append(3)

my_ll.print_list()


my_ll.pop()

my_ll.print_list()

my_ll.prepend(6)

my_ll.print_list()
