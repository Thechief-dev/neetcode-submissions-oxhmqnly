class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # res = 0

        # for i in range(len(s)):
        #     maxF = 0
        #     count = {}
        #     for j in range(i, len(s)):
        #         count[s[j]] = 1 + count.get(s[j], 0)
        #         maxF = max(maxF, count[s[j]])
        #         if (j - i + 1) - maxF <= k:
        #             res = max(res, j - i + 1)
        # return res


        res = 0

        charSet = set(s)

        for c in charSet:
            count = l  = 0
            for r in range(len(s)):
                if s[r] == c:
                    count += 1
                
                while (r - l + 1) - count > k:
                    if s[l] == c:
                        count -= 1
                    l += 1

                res = max(res, r - l + 1)

        return res
                