from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        result = deque()

        for num in arr:
            if not result or num >= result[0]:
                result.appendleft(num)
            else:
                result.append(num)

        return list(result)