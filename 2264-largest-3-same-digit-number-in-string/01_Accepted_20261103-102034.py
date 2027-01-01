class Solution:
    def largestGoodInteger(self, num: str) -> str:
        low = 0
        high = 3
        n = len(num)
        result = ""

        while high <= n:
            if num[low] == num[low+1] == num[low+2]:
                if num[low:high] > result:
                    result = num[low:high]

            low += 1
            high += 1

        return result