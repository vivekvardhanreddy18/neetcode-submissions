class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        b=None
        for i in sorted(nums):
            if i==b:
                return True
            b=i
        return False