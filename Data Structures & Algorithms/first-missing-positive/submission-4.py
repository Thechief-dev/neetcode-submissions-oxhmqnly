class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        missing = 1
        new_look= set(nums)
        for num in new_look:
            if num == missing:
                missing += 1
        else:
            return missing