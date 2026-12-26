class FreqStack:

    def __init__(self):
        self.freq = defaultdict(int)
        self.maxf = 0
        self.groups = defaultdict(list)


    def push(self, val: int) -> None:
        self.freq[val] += 1
        f = self.freq[val]
        self.maxf = max(self.maxf, f)
        self.groups[f].append(val)

    def pop(self) -> int:
        x = self.groups[self.maxf].pop()
        if len(self.groups[self.maxf]) == 0:
            self.maxf -= 1
        self.freq[x] -= 1
        return x



# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()