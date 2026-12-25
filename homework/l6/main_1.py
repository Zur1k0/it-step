import random

nums = [random.randint(1, 10) for _ in range(5)]

print(nums)

sum = 0
for num in nums:
    sum += num
print(f"ჯამი: {sum}")
print(f"საშუალო: {sum / len(nums)}")
