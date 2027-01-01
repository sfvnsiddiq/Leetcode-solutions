class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        word=str(num)
        n=len(word)
        low=0
        high=k
        count=0
        while high<=n:
            divident=int(word[low:high])
            if divident!=0 and num % divident==0:
                count+=1
            low+=1
            high+=1
        return count


            
                
                

        