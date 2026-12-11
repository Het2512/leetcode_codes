
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        n = len(s)
        m = len(t)

        if n > m:
            return False

        # Find earliest matching positions
        left = [-1] * n
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j < m:
                left[i] = j
                j += 1

        # Find latest matching positions
        right = [-1] * n
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j >= 0:
                right[i] = j
                j -= 1

        # Try replacing each character
        for i in range(n):

            # Check whether prefix can be matched
            if i > 0 and left[i - 1] == -1:
                continue

            # Check whether suffix can be matched
            if i < n - 1 and right[i + 1] == -1:
                continue

            before = -1 if i == 0 else left[i - 1]
            after = m if i == n - 1 else right[i + 1]

            if before < after - 0:
                if before + 1 < after:
                    return True

        return False
