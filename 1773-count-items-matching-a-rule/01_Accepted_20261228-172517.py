class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        
        index = {'type' : 0, 'color' : 1, 'name' : 2}
        count = 0

        for i in items:
            if i[index[ruleKey]] == ruleValue:
                count += 1
        
        return count