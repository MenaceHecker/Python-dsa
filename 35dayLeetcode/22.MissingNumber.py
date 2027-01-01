## Given an array nums containing n distinct numbers in the range [0, n], 
## return the only number in the range that is missing from the array.
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        check = set(nums)
        i = 0
        while i <= len(nums):
            if i not in check:
                return i 
            i += 1


        
 