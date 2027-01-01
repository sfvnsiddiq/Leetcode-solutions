class Solution:
    def generateTag(self, caption: str) -> str:
        result="#"
        words=caption.split()
        for i in range(len(words)):
            if i==0:
                result+=words[i].lower()
            else:
              result+=words[i].capitalize()
        if len(result)>100:
            result=result[0:100]
        return result

        