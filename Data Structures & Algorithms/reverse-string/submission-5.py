class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        stack = []

        for c in s:
            stack.append(c)
        i = 0
        while stack and i < len(s):
            s[i] = stack.pop()
            i+=1
        
        
        