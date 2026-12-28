
class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        
        d = r - l

        # Check if construction is possible
        if n - 1 > 2 * d:
            return [-1]

        # Minimum increasing part length
        k = max(1, n - 1 - d)

        ans = []

        # Strictly increasing part
        for i in range(k + 1):
            ans.append(r - k + i)

        # Strictly decreasing part
        for i in range(1, n - k):
            ans.append(r - i)

        return ans
