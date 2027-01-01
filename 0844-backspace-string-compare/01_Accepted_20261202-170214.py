class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def ogString(word):
            stack=[]
            for i in word:
                if i =='#' and stack:
                    stack.pop()
                elif i!='#':
                    stack.append(i)
            return stack
        return ogString(s)==ogString(t)
                


        