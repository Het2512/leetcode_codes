
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:

        n = len(nums)

        pref = [1] * n
        suff = [1] * n

        # Step 1: Build prefix array
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1

        # Step 2: Build suffix array
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        # Step 3: Maximum without replacement
        ans = max(max(pref), max(suff))

        # Step 4: Try replacing each element
        for i in range(n):

            left = pref[i - 1] if i > 0 else 0
            right = suff[i + 1] if i < n - 1 else 0

            # Replace current element and extend one side
            ans = max(ans, left + 1, right + 1)

            # Connect both sides if possible
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left + 1 + right)

        return ans
