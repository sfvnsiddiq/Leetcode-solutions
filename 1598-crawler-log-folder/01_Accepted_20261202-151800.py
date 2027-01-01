class Solution:
    def minOperations(self, logs: list[str]) -> int:
        arr=[]
        for st in logs:
            if arr and st=="../":
                arr.pop()
            elif st=='./':
                continue
            elif st!="../":
                arr.append(st)
        print(arr)
        return len(arr)