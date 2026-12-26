class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLen = len(nums) + 1
        total = 0

        l = 0

        for r in range(len(nums)):
            total += nums[r]
            
            while total >= target:
                minLen = min(r - l + 1, minLen)
                total -= nums[l]
                l += 1
        return 0 if minLen == len(nums) + 1 else minLen

        # for i in range(len(nums)):
        #     total = 0

        #     for j in range(i, len(nums)):
                    
        #         total += nums[j]
                
        #         if total >= target :
        #             minLen = min(minLen, (j - i + 1))
        #             break
        
        # return minLen if minLen <= len(nums) else 0
