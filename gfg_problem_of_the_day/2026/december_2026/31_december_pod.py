
class Solution:
    def rotation(self, n: int) -> list[int]:
        tree = [0] * (n + 1)

        def update(i):
            while i <= n:
                tree[i] += 1
                i += i & -i

        def kth(k):
            pos = 0
            bit = 1 << (n.bit_length() - 1)

            while bit:
                nxt = pos + bit
                if nxt <= n and tree[nxt] < k:
                    pos = nxt
                    k -= tree[nxt]
                bit >>= 1

            return pos + 1

        for i in range(1, n + 1):
            update(i)

        ans = [0] * n
        pos = 0

        for k in range(1, n + 1):
            remaining = n - k + 1

            # Move k positions forward and find empty slot
            pos = (pos + k) % remaining

            idx = kth(pos + 1)
            ans[idx - 1] = k

            # Remove this position
            i = idx
            while i <= n:
                tree[i] -= 1
                i += i & -i

            if remaining > 1:
                pos %= (remaining - 1)

        return ans
