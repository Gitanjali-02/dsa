
class Node:
    def __init__(self, rollno, name, marks):
        self.rollno = rollno
        self.name = name
        self.marks = marks
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert student at any position
    def insert(self, rollno, name, marks, pos):
        newnode = Node(rollno, name, marks)

        if pos == 1:
            newnode.next = self.head
            self.head = newnode
            return

        temp = self.head
        i = 1

        while temp is not None and i < pos - 1:
            temp = temp.next
            i += 1

        if temp is None:
            print("Invalid Position")
            return

        newnode.next = temp.next
        temp.next = newnode

    # Display all students
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp:
            print("Roll No:", temp.rollno)
            print("Name:", temp.name)
            print("Marks:", temp.marks)
            print("----------------")

            temp = temp.next

    # Delete student using roll number
    def delete(self, rollno):
        temp = self.head
        prev = None

        if temp is not None and temp.rollno == rollno:
            self.head = temp.next
            print("Student deleted")
            return

        while temp is not None and temp.rollno != rollno:
            prev = temp
            temp = temp.next

        if temp is None:
            print("Student not found")
            return

        prev.next = temp.next
        print("Student deleted")

    # Search student using roll number
    def search(self, rollno):
        temp = self.head

        while temp:
            if temp.rollno == rollno:
                print("Student Found")
                print("Name:", temp.name)
                print("Marks:", temp.marks)
                return

            temp = temp.next

        print("Student Not Found")

    # Find student with maximum marks
    def max_marks(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        maximum = temp

        while temp:
            if temp.marks > maximum.marks:
                maximum = temp

            temp = temp.next

        print("Student with Maximum Marks:")
        print("Roll No:", maximum.rollno)
        print("Name:", maximum.name)
        print("Marks:", maximum.marks)


# Main Program
ll = LinkedList()

ll.insert(1, "Amit", 85, 1)
ll.insert(2, "Rahul", 92, 2)
ll.insert(3, "Priya", 95, 3)
ll.insert(4, "Sneha", 78, 2)

print("\nAll Students:")
ll.display()

print("\nSearch Student:")
ll.search(2)

print("\nDelete Student:")
ll.delete(3)

print("\nAfter Deletion:")
ll.display()

print("\nMaximum Marks:")
ll.max_marks()