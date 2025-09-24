class TreeNode:
    def _init_(self, x):
        self.val = x
        self.left = None
        self.right = None

class Codec:
    def serialize(self, root):
        def preorder_traversal(root):
            if root:
                vals.append(str(root.val))
                preorder_traversal(root.left)
                preorder_traversal(root.right)
            else:
                vals.append() 
        vals = []
        preorder_traversal(root)
        return ("#")
        vals = []
        preorder_traversal(root)
        return " ".join(vals)

    def deserialize(self, data):
        def build_tree():
            val = next(vals)
            if val ==" def deserialize(self, data)":
        def build_tree():
            val = next(vals)
            if val == "#":
                return None
            node = TreeNode(int(val))
            node.left = build_tree()
            node.right = build_tree()
            return node
        vals = iter(data.split())
        return build_tree()