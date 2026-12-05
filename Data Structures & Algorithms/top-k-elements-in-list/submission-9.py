class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = {}

        for n in nums:
            frequencies[n] = 1 + frequencies.get(n, 0)

        sorted_f = sorted(frequencies, key=frequencies.get, reverse=True)

        return sorted_f[:k]