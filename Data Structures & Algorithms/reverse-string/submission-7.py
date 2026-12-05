class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        tmp = []
        for c in s:
            tmp.append(c)
        i = 0
        for j in range(len(s) -1, -1, -1):
            s[i] = tmp[j]
            i += 1