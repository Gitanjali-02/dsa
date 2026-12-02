class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None
class BST:
    def __init__(self):
        self.root=None

    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
            return
        else:
            temp=self.root
            while True:
                if newnode.data<temp.data:
                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left
                else:
                    if newnode.data>temp.data:
                        if temp.right is None:
                            temp.right=newnode
                            return
                        else:
                            temp=temp.right
    def inorder(self,temp):
        if temp is None:
            return
        else:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)
    def preorder(self,temp):
        if temp is None:
            return
        else:
            print(temp.data,end="")
            self.inorder(temp.left)
            self.inorder(temp.right)


    def postorder(self,temp):
        if temp is None:
            return
        else:
            self.inorder(temp.left)
            self.inorder(temp.right)
            print(temp.data,end=" ")
b=BST()
b.insert(Node(2))
b.insert(Node(3))
b.insert(Node(4))
b.inorder(b.root)
        



