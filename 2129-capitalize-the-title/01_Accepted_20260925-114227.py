class Solution:
    def capitalizeTitle(self, title: str) -> str:
       s=[]
       words=title.split()
       for i in words:
         if len(i)>2:
            s.append(i.title())
         else:
            s.append(i.lower())
       return " ".join(s)