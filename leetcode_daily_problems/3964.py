
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        coverage = 0

        for i in range(n):
            coverage += diff[i]

            # Position is not illuminated
            if coverage == 0:
                ans += 1

                # Place new bulb as far right as possible
                pos = min(i + 1, n - 1)
                right = min(n - 1, pos + 1)

                # New bulb covers current position immediately
                coverage += 1

                # Remove its coverage after its right boundary
                diff[right + 1] -= 1

        return ans
