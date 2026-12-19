class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        res = False

        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j] and abs(i - j) <=k:
                    res = True
                    return res
        return res
