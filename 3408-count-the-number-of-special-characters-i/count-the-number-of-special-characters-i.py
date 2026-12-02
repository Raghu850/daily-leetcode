class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        uppers = set()
        lowers = set()
        checked = set()
        count = 0
        for i in range(len(word)):
            if word[i].isupper():
                uppers.add(word[i])
                tolower = chr(ord(word[i]) + 32)
                if (tolower in lowers) and (tolower not in checked):
                    count += 1
                    checked.add(tolower)
            elif word[i].islower():
                lowers.add(word[i])
                toupper = chr(ord(word[i]) - 32)
                if (toupper in uppers) and (word[i] not in checked):
                    count += 1
                    checked.add(word[i])
        return count