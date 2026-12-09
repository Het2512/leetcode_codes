
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        # Store allowed replacements
        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        m = len(sub)
        n = len(s)

        # Check every substring of length m
        for i in range(n - m + 1):

            match = True

            for j in range(m):

                # Characters are already equal
                if s[i + j] == sub[j]:
                    continue

                # Check if replacement is allowed
                if sub[j] not in mp or s[i + j] not in mp[sub[j]]:
                    match = False
                    break

            if match:
                return True

        return False
