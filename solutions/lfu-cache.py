class Node:
    def __init__(self, key=-1, val=-1):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
        self.cnt = 1

class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.freq = {}
        self.tails = {}
        self.corr = {}
        self.mf = 1
    
    def delete(self, node, upd=True):
        if node.cnt == 0:
            return 
        nxt = node.next
        prev = node.prev
        nxt.prev = prev
        prev.next = nxt

        if (upd and
        self.freq[node.cnt].next == self.tails[node.cnt] and
        self.mf == node.cnt):
            self.mf = node.cnt + 1

    def insert(self, node, cnt):
        node.cnt = cnt
        if cnt not in self.freq:
            head = Node()
            tail = Node()
            head.next = tail
            tail.prev = head
            self.freq[cnt] = head
            self.tails[cnt] = tail
            if cnt <= self.mf:
                self.mf = cnt

        tail = self.tails[cnt]
        prev = tail.prev
        prev.next = node
        node.prev = prev
        node.next = tail
        tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.corr:
            return -1
        node = self.corr[key]   
        cnt = node.cnt
        self.delete(node)
        self.insert(node, cnt+1)
        return node.val        

    def put(self, key: int, value: int) -> None:
        if key in self.corr:
            node = self.corr[key]
            node.val = value

            cnt = node.cnt
            self.delete(node)
            self.insert(node, cnt + 1)
            return

        if len(self.corr) == self.capacity:
            head = self.freq[self.mf]
            node = head.next
            self.delete(node, False)
            del self.corr[node.key]

        node = Node(key, value)
        node.cnt = 1
        self.insert(node, 1)
        self.corr[key] = node
        self.mf = 1
        

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)