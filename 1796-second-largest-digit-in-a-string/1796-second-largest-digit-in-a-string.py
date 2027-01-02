class Solution:
    def secondHighest(self, s: str) -> int:
        
        d = set()

        for i in s:
            if i.isdigit():
                d.add(int(i))

        d = sorted(d, reverse=True)

        return d[1] if len(d) >= 2 else -1