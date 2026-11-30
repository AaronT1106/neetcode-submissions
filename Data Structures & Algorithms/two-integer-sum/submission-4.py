class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        goal = {}
        for i,n in enumerate(nums):
            diff = target - n 
            if diff in goal:
                return [goal[diff],i]
            goal[n] = i
            