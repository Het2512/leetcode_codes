
class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        return max(freq.values())
