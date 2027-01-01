class Solution:
    def find_max(self, arr):
        maxc = -1
        for i in range(256):
            maxc = max(maxc, arr[i])
        return maxc


   
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        f = [0] * 256
        low = 0
        res = float('-inf')

        for high in range(n):
            f[ord(s[high])] += 1

            maxcnt = self.find_max(f)
            length = high - low + 1
            diff = length - maxcnt

            while diff > k:
                f[ord(s[low])] -= 1
                low += 1

                maxcnt = self.find_max(f)
                length = high - low + 1
                diff = length - maxcnt

            length = high - low + 1
            res = max(res, length)
        return res