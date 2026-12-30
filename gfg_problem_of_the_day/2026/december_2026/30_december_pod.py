
class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()

        total = 0
        n = len(times)

        while n > 3:
            option1 = times[0] + 2 * times[1] + times[n - 1]
            option2 = 2 * times[0] + times[n - 2] + times[n - 1]

            total += min(option1, option2)
            n -= 2

        if n == 3:
            total += times[0] + times[1] + times[2]

        elif n == 2:
            total += times[1]

        elif n == 1:
            total += times[0]

        return total
