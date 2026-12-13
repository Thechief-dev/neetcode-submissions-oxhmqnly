class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        
        k = k % len(nums)
        k_until_end = nums[-k:]

        
        if k == 0:
            return

        for i in range(0, len(nums) - k):
            k_until_end.append(nums[i])

        for i in range(len(nums)):
            nums[i] = k_until_end[i]
        
