class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)
        times = len(nums) // 3
        bucket = []

        for num in nums:
            count[num] += 1
        for key, val in count.items():
            if val <= times:
                continue
            else:
                bucket.append(key)
        
        return bucket

