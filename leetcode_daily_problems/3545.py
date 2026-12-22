
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        # Count frequency of each character
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        # Get frequencies in ascending order
        counts = sorted(freq.values())

        # Number of distinct characters to remove
        d = len(counts) - k

        if d <= 0:
            return 0

        # Remove least frequent characters
        return sum(counts[:d])
