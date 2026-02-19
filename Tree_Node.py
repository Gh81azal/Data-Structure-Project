class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

    def insert(self, val):
        if val < self.val:
            if self.left is None:
                self.left = TreeNode(val)
            else:
                self.left.insert(val)
        else:
            if self.right is None:
                self.right = TreeNode(val)
            else:
                self.right.insert(val)


def count_nodes(root):
    if not root:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def count_leaves(root):
    if not root:
        return 0
    if not root.left and not root.right:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)


def count_deg1(root):
    if not root:
        return 0
    cnt = 1 if (root.left is None) != (root.right is None) else 0
    return cnt + count_deg1(root.left) + count_deg1(root.right)


def count_deg2(root):
    if not root:
        return 0
    cnt = 1 if root.left and root.right else 0
    return cnt + count_deg2(root.left) + count_deg2(root.right)


def sum_tree(root):
    if not root:
        return 0
    return root.val + sum_tree(root.left) + sum_tree(root.right)


def preorder(root):
    if not root:
        return
    print(root.val)
    preorder(root.left)
    preorder(root.right)


def search_tree(root, target):
    if not root:
        return False
    if root.val == target:
        return True
    return search_tree(root.left, target) or search_tree(root.right, target)


def max_value(root):
    if not root:
        return float("-inf")
    return max(root.val, max_value(root.left), max_value(root.right))



if __name__ == "__main__":
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(7)
    root.right.right = TreeNode(18)

    preorder(root)
    print("---------------------")
    print( count_nodes(root))
    print( count_leaves(root))
    print( count_deg1(root))
    print( count_deg2(root))
    print( sum_tree(root))
    print( search_tree(root, 7))
    print( search_tree(root, 20))
    print( max_value(root))
