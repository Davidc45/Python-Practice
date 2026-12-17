# Time Complexity: O(n) -> We have to iterate through the array at least once
# Space complexity: O(n) -> We have to create an n sized hash map based on array size
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # initialize an empty hash map
        seen = {}
        # iterate through the array and enumerate it so you get the index along with the value while depackaging both values to i, num
        for i, num in enumerate(nums):
            # calculate the needed value based on the current number with the difference from the target value
            complement = target - num
            # check for value in hash map
            if complement in seen:
                # if complement is in hash we have found both numbers and can return both
                return [seen[complement], i]
            # if not found we can store the number value as the key and the index as the value
            seen[num] = i
