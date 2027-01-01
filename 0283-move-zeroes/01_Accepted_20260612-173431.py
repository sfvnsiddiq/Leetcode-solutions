class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        n=len(nums)
        i=0
        j=0
        for i in range(n):
            if nums[i]!=0:
                nums[i],nums[j]=nums[j],nums[i]
                j+=1

        """
        Do not return anything, modify nums in-place instead.
        """
        