
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:

        n = len(nums)

        # L[i] = longest arithmetic subarray ending at i
        L = [1] * n

        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2

        # R[i] = longest arithmetic subarray starting at i
        R = [1] * n

        for i in range(n-2, -1, -1):
            if i + 2 < n and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2

        # Without making any replacement
        ans = max(L)

        for i in range(n):

            # Extend from left
            if i > 0:
                ans = max(ans, L[i-1] + 1)

            # Extend from right
            if i < n-1:
                ans = max(ans, R[i+1] + 1)

            # Connect left and right by replacing nums[i]
            if 0 < i < n-1:

                total = nums[i-1] + nums[i+1]

                # Replacement must be an integer midpoint
                if total % 2 == 0:

                    d = total // 2 - nums[i-1]

                    left = L[i-1]
                    right = R[i+1]

                    # Check left-side difference
                    if left >= 2 and nums[i-1] - nums[i-2] != d:
                        left = 1

                    # Check right-side difference
                    if right >= 2 and nums[i+2] - nums[i+1] != d:
                        right = 1

                    ans = max(ans, left + 1 + right)

        return ans
