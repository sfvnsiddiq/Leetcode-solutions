class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        letter_to_word = {}
        sett = set()

        for i in range(len(pattern)):
            if pattern[i] not in letter_to_word:
                if words[i] in sett:
                    return False
                else:
                    letter_to_word[pattern[i]] = words[i]
                    sett.add(words[i])

            elif letter_to_word[pattern[i]] != words[i]:
                return False

        return True