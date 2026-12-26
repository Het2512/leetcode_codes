class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        ans = set()

        for bulb in bulbs:
            if bulb in ans:
                ans.remove(bulb)
            else:
                ans.add(bulb)

        return sorted(ans)