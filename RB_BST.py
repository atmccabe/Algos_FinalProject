import matplotlib.pyplot as plt
import networkx as nx 


# Node class for tree buidling
class Node:
    def __init__(self, data):
        self.data = data # values is stored
        self.color = "RED" # new nodes start RED
        self.left = None # pointer for left child 
        self.right = None # pointer for right child
        self.parent = None # pointer for parent node 

#Red-Black tree class 
class RedBlackTree:
    def __init__(self):
        self.NIL = Node(0) #create a NIL node
        self.NIL.color = "BLACK"
        self.NIL.left = self.NIL # NIL childern point to itself
        self.NIL.right = self.NIL
        self.root = self.NIL

    # Moves nodes down to the left
    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left != self.NIL: # updates parent node 
            y.left.parent = x

        y.parent = x.parent # move y into x position

        if x.parent is None: # updates root or parents child
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x # end
        x.parent = y

    # Moves nodes down to the right
    def right_rotate(self, x):
        y = x.left
        x.left = y.right

        if y.right != self.NIL:
            y.right.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    # Checks logic of Red-Black Trees, to avoid double colors. 
    def fix_insert(self, k):
        while k != self.root and k.parent.color == "RED":

            # checks to see if the parent is red
            if k.parent == k.parent.parent.left: 
                uncle = k.parent.parent.right

                # Case 1 if uncle is red
                if uncle.color == "RED":
                    k.parent.color = "BLACK"
                    uncle.color = "BLACK"
                    k.parent.parent.color = "RED"
                    k = k.parent.parent

                else: # Case 2: triangle shape
                    if k == k.parent.right:
                        k = k.parent
                        self.left_rotate(k)
                        
                    # Case 3: line shape
                    k.parent.color = "BLACK"
                    k.parent.parent.color = "RED"
                    self.right_rotate(k.parent.parent)

            else: # Mirror case
                uncle = k.parent.parent.left

                if uncle.color == "RED":
                    k.parent.color = "BLACK"
                    uncle.color = "BLACK"
                    k.parent.parent.color = "RED"
                    k = k.parent.parent

                else:
                    if k == k.parent.left:
                        k = k.parent
                        self.right_rotate(k)

                    k.parent.color = "BLACK"
                    k.parent.parent.color = "RED"
                    self.left_rotate(k.parent.parent)

        self.root.color = "BLACK" # Root must always be black

    # inserting a new valuse
    def insert(self, data):
        node = Node(data)
        node.left = self.NIL
        node.right = self.NIL

        parent = None
        current = self.root

        while current != self.NIL: # BST tree insertion
            parent = current

            if node.data < current.data:
                current = current.left
            else:
                current = current.right

        node.parent = parent

        if parent is None:
            self.root = node
        elif node.data < parent.data:
            parent.left = node
        else:
            parent.right = node

        if node.parent is None: # Handle edge case
            node.color = "BLACK"
            return

        if node.parent.parent is None:
            return

        self.fix_insert(node)

    def inorder(self, node):
        if node != self.NIL:
            self.inorder(node.left)
            print(f"{node.data}({node.color})", end=" ")
            self.inorder(node.right)

    def get_root(self):
        return self.root


# Building animation graph 
    def build_graph(self, node, graph, pos, x=0, y=0, layer=1):
        if node == self.NIL:
            return

        graph.add_node(node.data, color=node.color)
        pos[node.data] = (x, y)

        if node.left != self.NIL:
            graph.add_edge(node.data, node.left.data)
            self.build_graph(
                node.left,
                graph,
                pos,
                x - 1 / layer,
                y - 1,
                layer + 1
            )

        if node.right != self.NIL:
            graph.add_edge(node.data, node.right.data)
            self.build_graph(
                node.right,
                graph,
                pos,
                x + 1 / layer,
                y - 1,
                layer + 1
            )

    def draw_tree(self, title="Red-Black Tree"):
        graph = nx.DiGraph()
        pos = {}

        self.build_graph(self.root, graph, pos)

        node_colors = []

        for node in graph.nodes:
            if graph.nodes[node]["color"] == "RED":
                node_colors.append("red")
            else:
                node_colors.append("black")

        plt.clf()

        nx.draw(
            graph,
            pos,
            with_labels=True,
            node_color=node_colors,
            font_color="white",
            node_size=1200,
            font_size=10,
            font_weight="bold",
            arrows=False
        )

        plt.title(title)
        plt.pause(1.2)

# Main tree
tree = RedBlackTree()

numbers = [10, 20, 30, 15, 25, 22, 27, 23, 24, 26]

plt.figure(figsize=(9, 6))

for num in numbers:
    tree.insert(num)
    tree.draw_tree("After inserting " + str(num))

root = tree.get_root()

print("Root:", root.data, "Color:", root.color)

print("Inorder Traversal -> ", end="")
tree.inorder(root)

plt.show()