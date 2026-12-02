
class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.total_leaf_node = 0

    def insert(self, newnode):
        if self.root is None:
            self.root = newnode
            return

        temp = self.root

        while True:
            if newnode.data < temp.data:
                if temp.left is None:
                    temp.left = newnode
                    break
                else:
                    temp = temp.left

            else:
                if temp.right is None:
                    temp.right = newnode
                    break
                else:
                    temp = temp.right

    def inorder(self, temp):
        if temp is None:
            return

        self.inorder(temp.left)
        print(temp.data, end=" ")

        if temp.left is None and temp.right is None:
            self.total_leaf_node += 1

        self.inorder(temp.right)

    def preorder(self, temp):
        if temp is None:
            return

        print(temp.data, end=" ")
        self.preorder(temp.left)
        self.preorder(temp.right)

    def postorder(self, temp):
        if temp is None:
            return

        self.postorder(temp.left)
        self.postorder(temp.right)
        print(temp.data, end=" ")


b = BST()

b.insert(Node(1))
b.insert(Node(7))
b.insert(Node(10))
b.insert(Node(5))
b.insert(Node(34))

print("Inorder:")
b.inorder(b.root)

print("\nPreorder:")
b.preorder(b.root)

print("\nPostorder:")
b.postorder(b.root)

print("\nTotal Leaf Nodes:", b.total_leaf_node)
