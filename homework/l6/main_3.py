import random

nums = [random.randint(-50, 50) for _ in range(20)]
nums2 = [nums[i] for i in range(len(nums)) if nums[i] % 2 == 0]

print(nums)
print(nums2)
