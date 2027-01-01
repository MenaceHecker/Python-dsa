## Given an array nums of n integers where nums[i] is in the range [1, n], 
# return an array of all the integers in the range [1, n] that do not appear in nums.

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        check = set(nums) ##Direct conversion to set to remove duplicates and allow for O(1) lookups
        results = []
        for num in range(1, len(nums) + 1):
            if num not in check:
                results.append(num)
        return results