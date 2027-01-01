class Solution:
    def rob(self, nums: list[int]) -> int:
        
        p2 = 0
        p1 = 0

        for num in nums:
            c = max(p1, p2 + num)
            p2 = p1
            p1 = c
        
        return p1