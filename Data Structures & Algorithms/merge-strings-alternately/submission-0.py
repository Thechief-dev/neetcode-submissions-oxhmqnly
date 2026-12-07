class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        together = ""
        i = 0

        while i < len(word1) and i < len(word2):
            together += word1[i]
            together += word2[i]
            i += 1
        
        if i < len(word1):
            together += word1[i:]
        if i < len(word2):
            together += word2[i:]

        return together