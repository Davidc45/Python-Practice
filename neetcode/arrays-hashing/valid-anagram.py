# Time Complexity: O(n) we iterate through n size of arrays which technically is O(n + n) but simplifies to O(n)
# Space Complexity: O(1) limited to lowercase english char we have a 26 size cap therefore it is considered O(1) since space stops growing and doesn't depend on the size of n
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = {}
        # iterate through s and initialize or increment the values
        for c in s:
            counts[c] = counts.get(c, 0) + 1
        # compare t with s, if value non-existant or the char is already at 0 in map we can exit early otherwise decrement
        for c in t:
            if counts.get(c, 0) == 0:
                return False
            counts[c] -= 1
        return True
