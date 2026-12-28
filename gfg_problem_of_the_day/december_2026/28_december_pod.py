
class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        def sumMax():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or arr[stack[-1]] < arr[i]):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    total += arr[mid] * (mid - left) * (right - mid)

                stack.append(i)

            return total

        def sumMin():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or arr[stack[-1]] > arr[i]):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    total += arr[mid] * (mid - left) * (right - mid)

                stack.append(i)

            return total

        return sumMax() - sumMin()
