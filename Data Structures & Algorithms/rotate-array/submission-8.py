class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        n = len(nums)

        k = k % n 


        if k == 0:
            return
        
        copy_k = nums[-k:]
        
        rest = n - k
        for i in range(rest):
            copy_k.append(nums[i])

        for i in range(len(copy_k)):
            nums[i] = copy_k[i]
