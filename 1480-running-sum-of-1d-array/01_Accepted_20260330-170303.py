class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        res=[]
        cs=0
        for i in nums:
             cs+=i
             res.append(cs)
        return res
        
                 