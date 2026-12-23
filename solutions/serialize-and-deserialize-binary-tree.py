# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        arr = []
        q = deque([root])
        while q:
            node = q.popleft()
            if not node:
                arr.append("*|")
                continue
            arr.append(f"{node.val}|")
            q.append(node.left)
            q.append(node.right)  
        return "".join(arr)

    def deserialize(self, data):
        arr = data.split("|")
        arr.pop()
        if arr[0] == "*":
            return None
        root = TreeNode(int(arr[0]))
        q = deque([(root)])
        i = 0
        while q:
            node = q.popleft()
            if i >= len(arr):
                continue 
            lval = arr[i]
            i += 1
            if i < len(arr):
                rval = arr[i]
            i += 1
            if lval != "*":
                node.left = TreeNode(int(lval))
                q.append(node.left)
            if rval != "*":
                node.right = TreeNode(int(rval))
                q.append(node.right)
        return root



# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))