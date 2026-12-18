
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        suffix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        for i in range(n - 1, -1, -1):
            suffix_cost[i] = suffix_cost[i + 1] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):

                sum_nums = prefix_nums[j + 1]
                sum_cost = prefix_cost[j + 1] - prefix_cost[i]

                current = (
                    (sum_nums + k) * sum_cost
                    + dp[j + 1]
                    + k * suffix_cost[j + 1]
                )

                dp[i] = min(dp[i], current)

        return dp[0]
