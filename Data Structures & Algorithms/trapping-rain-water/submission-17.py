class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        l = 0
        r = len(height) - 1

        res = 0

        maxL, maxR = height[l], height[r]

        while l < r:
            if maxL < maxR:
                l += 1
                maxL = max(maxL, height[l])
                res += maxL - height[l] # DRY RAN. First will be negative value
            else:
                r -= 1
                maxR = max(maxR, height[r])
                res += maxR - height[r] # DRY RAN. First will be negative value.
        return res