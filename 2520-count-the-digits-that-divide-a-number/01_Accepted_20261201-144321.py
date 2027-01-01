class Solution:
    def countDigits(self, num: int) -> int:
        div_count=0
        n=num
        while n>0:
            rem=n%10
            if num%rem==0:
                div_count+=1
            n=n//10
        return div_count

        