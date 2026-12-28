class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}
        for i in range(len(nums)):
            num = nums[i]
            if (target-num) in hashmap:
                return [i, hashmap[target-num]]
            hashmap[num] = i