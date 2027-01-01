class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        def dgs(n):
            sum=0
            while n>0:
              rem=n%10
              sum+=rem
              n=n//10
            return sum
        element_sum=0
        digit_sum=0
        for i in nums:
            element_sum+=i
            digit_sum+=dgs(i)
        return abs(element_sum-digit_sum)