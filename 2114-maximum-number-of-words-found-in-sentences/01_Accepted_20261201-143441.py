class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_count=0
        for i in sentences:
            leng=len(i.split())
            if leng>max_count:
                max_count=leng
        return max_count

        