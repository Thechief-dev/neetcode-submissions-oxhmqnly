class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        temp =  []

        for c in s:
            temp.append(c)
        print(temp)
        temp.reverse()
        print(temp)
        for i in range(len(s)):
            s[i]= temp[i]
        
        
        