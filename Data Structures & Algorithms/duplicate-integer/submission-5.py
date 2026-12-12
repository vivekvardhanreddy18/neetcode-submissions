class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = sorted(nums)
        b=None
        for i in a:
            if i==b:
                return True
            b=i
        return False