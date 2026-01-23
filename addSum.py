from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i]+nums[j]==target and i!=j:
                    return [i, j]

# Started this from leet code, so didn't code the first def and class
# This code is supposed to return the indices of the two numbers that add up to the target
# Example: nums = [2,7,11,15], target = 9 -> return [0,1] because nums[0]+nums[1]=9