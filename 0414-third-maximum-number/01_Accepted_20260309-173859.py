class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        res = sorted(set(nums))
        if len(res) < 3:
            return res[-1]
        else:
            return res[-3]