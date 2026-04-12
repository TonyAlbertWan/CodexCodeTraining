nums = [1,3,4,2,2]
left = 1
right = len(nums) - 1
while left != right:
    mid = (left + right) // 2
    bigger = 0
    smaller = 0
    for i in range(len(nums)):
        if nums[i] <= mid:
            smaller += 1
    if mid >= smaller:
        left = mid + 1
    elif mid < smaller:
        right = mid - 1
