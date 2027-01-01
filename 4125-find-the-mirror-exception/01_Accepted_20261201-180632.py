class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        def rev(n):
            rev=0
            while n>0:
                rem=n%10
                rev=rev*10+rem
                n=n//10
            return rev
        nums=set(nums)
        for i in nums:
            if rev(i) not in nums:
                return i
        return -1