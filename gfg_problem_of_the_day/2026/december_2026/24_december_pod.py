
from collections import deque

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        n = len(arr)

        def valid(length):
            dq = deque()
            total = sum(arr[:length])

            for i in range(length):
                while dq and arr[dq[-1]] <= arr[i]:
                    dq.pop()
                dq.append(i)

            if arr[dq[0]] * length - total <= k:
                return True

            for right in range(length, n):
                left = right - length + 1
                total += arr[right] - arr[right - length]

                while dq and dq[0] < left:
                    dq.popleft()

                while dq and arr[dq[-1]] <= arr[right]:
                    dq.pop()

                dq.append(right)

                if arr[dq[0]] * length - total <= k:
                    return True

            return False

        low, high = 1, n
        ans = 1

        while low <= high:
            mid = (low + high) // 2

            if valid(mid):
                ans = mid
                low = mid + 1
            else:
                high = mid - 1

        return ans
