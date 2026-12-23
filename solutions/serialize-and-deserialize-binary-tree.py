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
        root = TreeNode()
        arr = data.split("|")
        arr.pop()
        print(arr)

        # def dfs(idx):
        #     val = int(arr[idx]) if arr[idx] != "*" else None
        #     if val == None:
        #         return None
        #     node = TreeNode(val)
        #     if 2*idx < len(arr):
        #         node.left = dfs(2*idx)
        #     if 2*idx+1 < len(arr):
        #         node.right = dfs(2*idx+1)
        #     return node
        # return dfs(0)

            



# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))