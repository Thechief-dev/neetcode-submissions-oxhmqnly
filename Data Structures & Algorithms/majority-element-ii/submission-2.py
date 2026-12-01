class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dummy = set(nums[:])

        res = []

        for num in dummy:
            if nums.count(num) > (len(nums) // 3):
                res.append(num)
        return res
