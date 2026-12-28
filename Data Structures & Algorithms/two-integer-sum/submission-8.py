class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            num = nums[i]
            if (target-num) in hashmap:
                return [hashmap[target-num], i]
            hashmap[num] = i