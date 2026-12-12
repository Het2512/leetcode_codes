
class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        nums.sort()

        n = len(nums)

        best = max(
            abs(nums[0] * nums[n-1]),
            abs(nums[0] * nums[1]),
            abs(nums[n-2] * nums[n-1])
        )

        return best * 100000
