def freq(nums):  # returns {value: count}
    seen = {}
    for num in nums:
        seen[num] = seen.get(num, 0) + 1
    return seen


def two_sum(nums, target):  # returns [i, j]
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i


print(freq([1, 2, 2, 3, 3, 3]))  # {1: 1, 2: 2, 3: 3}
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
