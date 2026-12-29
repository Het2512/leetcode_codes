
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        prereq = [0] * n

        for u, v in edges:
            prereq[v] |= (1 << u)

        total = 1 << n

        dp = [-1] * total
        dp[0] = 0

        for mask in range(total):

            if dp[mask] == -1:
                continue

            position = mask.bit_count() + 1

            for node in range(n):

                bit = 1 << node

                # Skip already processed nodes
                if mask & bit:
                    continue

                # Check whether all prerequisites are processed
                if (prereq[node] & mask) == prereq[node]:

                    new_mask = mask | bit

                    profit = dp[mask] + score[node] * position

                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[total - 1]
