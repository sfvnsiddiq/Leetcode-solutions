class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        search=set(nums)
        low=min(nums)

        high=max(nums)
        result=[]
        for i in range(low,high+1):
            if i not in search:
                result.append(i)
        return result

            
            