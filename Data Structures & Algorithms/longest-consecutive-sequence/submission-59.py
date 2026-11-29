class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        unique_elements = set(nums)

        for num in unique_elements:
            if num - 1 not in unique_elements:
                increasing = 1
                while (num + increasing) in unique_elements:
                    increasing += 1
                longest = max(longest, increasing)
        return longest