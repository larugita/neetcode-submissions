class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {}
        for num in nums:
            if num not in hashmap:
                hashmap[num] = 1
            else:
                hashmap[num] += 1
        hashmap = dict(sorted(hashmap.items(), key=lambda x: x[1], reverse=True))
        res = []
        for i in range(k):
            arr = list(hashmap.keys())
            res.append(arr[i])
        return res