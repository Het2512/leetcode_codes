class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        ans = [presum[0]]

        for i in range(1, len(presum)):
            ans.append(presum[i] - presum[i - 1])

        return ans