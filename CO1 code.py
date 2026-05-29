class Node:
    def __init__(self, order_id, price):
        self.order_id = order_id
        self.price = price
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def get_height(self, node):
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, y):
        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def insert(self, root, order_id, price):

        if not root:
            return Node(order_id, price)

        if price > root.price:
            root.left = self.insert(root.left, order_id, price)
        else:
            root.right = self.insert(root.right, order_id, price)

        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        balance = self.get_balance(root)

        # LL
        if balance > 1 and price > root.left.price:
            return self.right_rotate(root)

        # RR
        if balance < -1 and price < root.right.price:
            return self.left_rotate(root)

        # LR
        if balance > 1 and price < root.left.price:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL
        if balance < -1 and price > root.right.price:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def preorder(self, root):
        if root:
            print(f"Order #{root.order_id} -> ₹{root.price}")
            self.preorder(root.left)
            self.preorder(root.right)


orders = [
    (101, 2980),
    (102, 2965),
    (103, 2992),
    (104, 2985),
    (105, 2970),
    (106, 2998),
    (107, 2978),
    (108, 2988),
    (109, 2982),
    (110, 2995),
    (111, 2972),
    (112, 2990),
    (113, 2986),
    (114, 2975)
]

best_ask = 2988

tree = AVLTree()
root = None

print("Orders matched immediately:\n")

for oid, price in orders:
    if price >= best_ask:
        print(f"Order #{oid} @ ₹{price} matched and removed")
    else:
        root = tree.insert(root, oid, price)

print("\nRemaining Orders in AVL Tree:\n")
tree.preorder(root)