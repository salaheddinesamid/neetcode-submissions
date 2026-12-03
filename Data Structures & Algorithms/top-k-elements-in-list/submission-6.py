class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}

        for num in nums:
            if num in m:
                m[num] += 1

            else:
                m[num] = 1

        sorted_nums = sorted(m, key=m.get, reverse=True)

        return sorted_nums[:k]