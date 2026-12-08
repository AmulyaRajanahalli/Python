class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_begin(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new

    def insert_end(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new

    def delete(self, key):
        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            return

        while temp.next and temp.next.data != key:
            temp = temp.next

        if temp.next:
            temp.next = temp.next.next

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# Main Program
l = LinkedList()

l.insert_begin(20)
l.insert_begin(10)
l.insert_end(30)
l.insert_end(40)

print("After Insertion:")
l.display()

l.delete(30)

print("After Deletion:")
l.display()





               command=lambda x=b: press(x)).grid(row=r, column=c)
