class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res = []

        times = len(nums) // 3
        counter = defaultdict(int)

        for num in nums:
            counter[num] += 1
            
        for k, v in counter.items():
            if v > times:
                res.append(k)
        return res

