class HashMap:
    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]     # 8 个空桶

    def _index(self, key):
        return hash(key) % self.size                  # 落到第几个桶

    def put(self, key, value):
        # 你来写：
        # 1. 算出桶的编号
        # 2. 在桶里找有没有这个 key：有就改 value
        # 3. 没有就 append 一个 [key, value]
        if len(self) > self.size * 0.75:     # 装载因子超过 0.75 就扩容
            self._resize()
        idx = self._index(key)
        bucket = self.buckets[idx]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i][1] = value
                return
        bucket.append([key, value])
        
        
    def get(self, key):
        # 你来写：算出桶号，在桶里找 key，找到返回 value，找不到返回 None
        idx = self._index(key)
        bucket = self.buckets[idx]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                return bucket[i][1]
        return None

    def __len__(self):
        # 你来写：所有桶里的元素个数加起来（用 today 学的 __len__）
        return sum(len(b) for b in self.buckets)

    def __str__(self):
        # 你来写：每个桶一行，比如 {0: [(a, 1)], 1: [...]}
        lines = []
        for i in range(self.size):
            lines.append(f"{i}:{self.buckets[i]}")
        return "\n".join(lines)

    def _resize(self):
        old_buckets = self.buckets
        self.size *= 2
        self.buckets = [[] for _ in range(self.size)]
        for bucket in old_buckets:
            for key, value in bucket:        # 解包，pair 是 [key, value]
                self.put(key, value)         # 重新算哈希、重新放


    

h = HashMap(4)
for k in "abcdefgh":     # 8 个键
    h.put(k, k.upper())
print(h)
print(len(h))

