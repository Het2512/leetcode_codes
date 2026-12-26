class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)

        # Store the original position of each element
        a = sorted((x, i) for i, x in enumerate(arr))
        pos = [i for x, i in a]

        ans = 0
        i = 0

        while i < n:
            ans += 1
            j = i
            increasing = False

            while j + 1 < n:
                if pos[j + 1] < pos[j]:
                    if increasing:
                        break
                else:
                    increasing = True

                j += 1

            i = j + 1

        return ans