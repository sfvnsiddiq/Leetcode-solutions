class Solution:
    def findsum(self,x):
        total=0
        while x:
          rem=x%10
          total+=rem
          x=x//10
        return total
        
    def smallestIndex(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if self.findsum(nums[i])==i:
                return i
        return -1

        