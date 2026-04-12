height = [0,1,0,2,1,0,1,3,2,1,2,1]
ans = 0
left = 1
right = len(height) - 2
left_max = height[left - 1]
right_max = height[right + 1]

while left <= right:
    if left_max < right_max:
        contain = max(left_max-height[left], 0)
        ans += contain
        # 更新 left_max
        left_max = max(left_max, height[left])
        left += 1
    else:
        # 计算当前 right 位置能接的水量
        contain = max(right_max-height[right], 0)
        ans += contain
        # 更新 right_max
        right_max = max(right_max, height[right])
        right -= 1
print(ans)
