class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        r=""
        arr=s.split()
        r=arr[0:k]
        return " ".join(r)
         
        