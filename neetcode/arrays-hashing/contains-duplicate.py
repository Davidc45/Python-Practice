# Time Complexity: O(n) -> we have to iterate through the n sized array once
# Space Complexity: O(n) -> we have to create a hash set of size n
class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        # create a hash set to keep track of values
        seen = set()
        # iterate through the array
        for num in nums:
            # if num in set then it is a duplicate
            if num in seen:
                return True
            # if not a duplicate we will add to keep track for next iteration
            seen.add(num)
        # after iterating through the array if no duplicates are found we return False
        return False
