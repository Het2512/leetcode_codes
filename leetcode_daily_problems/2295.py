
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        mp = {}

        # Store number -> index
        for i in range(len(nums)):
            mp[nums[i]] = i

        # Apply operations
        for old, new in operations:
            idx = mp[old]

            nums[idx] = new

            mp[new] = idx
            del mp[old]

        return nums
