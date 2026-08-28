# A binary tree is a hierarchical data structure in which each node has at most two children, referred to as the left and right child. 
# Core operations: insert, delete, search, traverse (in-order, pre-order, post-order)
# It us used to manage hierarchical data and for efficient searching and sorting.

#SECTION - EXAMPLE USAGE: (manual way of doing it) 

class TreeNode:
    def __init__(self, value):
        self.value = value 
        self.left = None 
        self.right = None
        
# this is your root, head     
root = TreeNode(1)

# adding children to the root node
root.left = TreeNode(2)
root.right = TreeNode(3)

# adding children to the left child of the root node
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

# visual representation of the binary tree:
#       1
#      / \
#     2   3
#    / \
#   4   5


#SECTION - EXAMPLE USAGE: (new way of doing it) -> so instead of manually adding each one, all you do is .add() follows binary tree rules and palces where it needs to go 

# holds one value, plus two pointers to other nodes
class TreeNode:
    def __init__(self, value):
        self.value = value 
        self.left = None 
        self.right = None

      
# holds the entry point, and knows the rules for placing and walking
class BinaryTree:

    # start empty so the "if self.root is None" check below can actually happen
    def __init__(self):
        self.root = None
        self.size = 0

    def add(self, value):

        # if there is no root make the new value the root
        if self.root is None:
            self.root = TreeNode(value)

        # else walk down the tree and find a spot for the new value
        else:                   # current / value 
            self._add_recursive(self.root, value)

        # add to the size of the tree
        self.size += 1


    # the _ prefix means "internal helper" - not meant to be called from outside
    def _add_recursive(self, current, value):

        # smaller goes left
        if value < current.value:
            if current.left is None:
                current.left = TreeNode(value)  # found an empty spot, done
            else:
                self._add_recursive(current.left, value)  # keep walking down

        # bigger (or equal) goes right
        else:
            if current.right is None:
                current.right = TreeNode(value)
            else:
                self._add_recursive(current.right, value)


    # makes an empty list and gives it to the recursive function to fill up with values
    def in_order(self):
        values = []
        self._in_order_recursive(self.root, values)
        return values


    # Go do my whole left side first
    # Then write my own value down
    # Then go do my whole right side
    def _in_order_recursive(self, current, values):
        
        
        if current is None:  # base case - fell off the bottom of the tree
            return

        self._in_order_recursive(current.left, values)   # everything smaller
        values.append(current.value)                     # then me
        self._in_order_recursive(current.right, values)  # then everything bigger


tree = BinaryTree()

tree.add(8)
tree.add(3)
tree.add(10)
tree.add(1)
tree.add(6)
tree.add(4)

# in-order traversal of a BST always comes out sorted
print(tree.in_order())  # [1, 3, 4, 6, 8, 10]
print(tree.size)        # 6

#       8
#      / \
#     3   10
#    / \
#   1   6
#      /
#     4


# ----------------------------------

#!SECTION CODING QUESTION (Invert a Binary Tree)

class TreeNode:
    def __init__(self, value):
        self.value = value 
        self.left = None
        self.right = None 
        
    
def invertTree(root: TreeNode) -> TreeNode:
    
    # base case
    if root is None:
        return None
    
    # swap the left and right children
    placeholder = root.left
    root.left = root.right
    root.right = placeholder
    
    # recursively invert the left and right subtrees
    invertTree(root.left)
    invertTree(root.right)

    return root


# same left -> me -> right walk as before, just written as a plain function
def in_order(node, values=None):
    if values is None:
        values = []

    if node is None:
        return values

    in_order(node.left, values)
    values.append(node.value)
    in_order(node.right, values)

    return values


#       4
#      / \
#     2   7
#    / \
#   1   3

root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

print("before:", in_order(root))   # [1, 2, 3, 4, 7]

invertTree(root)

print("after: ", in_order(root))   # [7, 4, 3, 2, 1]






