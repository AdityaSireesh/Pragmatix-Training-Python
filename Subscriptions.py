nums = [1, 3, 5, 7, 9]
k = 4
l = 0
r = 0
c = 0
while l <= r and r < len(nums):
    if nums[r] - nums[l] <= k:
        if (r - l + 1) > c:
            c = r - l + 1
        r += 1
    else:
        l += 1
print("Max length:", c)