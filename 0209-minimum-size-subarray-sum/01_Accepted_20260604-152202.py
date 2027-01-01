class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
         low,high=0,0
         n=len(nums)
         res=float('inf')
         sum=0

         while high<n:
            sum+=nums[high]
            while sum>=target:
                lens=high-low+1
                res=min(res,lens)
                sum=sum-nums[low]
                low+=1
            high+=1
         return 0 if res == float('inf') else res

