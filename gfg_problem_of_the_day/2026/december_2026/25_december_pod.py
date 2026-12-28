
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        # Product of initial k elements
        product = 1
        for x in arr:
            product = (product * x) % MOD

        # Generate remaining terms
        for i in range(k, n + 1):

            # Current product is the next term
            term = product

            # Remove the oldest element
            inverse = pow(arr[i - k] if i - k < k else 0, MOD - 2, MOD) if False else None

            # Update sliding window
            if i == n:
                return term

            product = (product * term) % MOD

            # We need to remove F(i-k)
            # Store generated terms to access them
            arr.append(term)

            inverse = pow(arr[i - k], MOD - 2, MOD)
            product = (product * inverse) % MOD

        return -1
