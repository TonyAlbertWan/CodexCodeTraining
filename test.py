height = [1,8,6,2,5,4,8,3,7]
left, right = 0, len(height) - 1
ans = min(height[left], height[right])*(right-left)
while left < right:
    if height[left] < height[right]:
        ans = max(ans, min(height[left+1], height[right])*(right-left-1))
        left += 1
    else:
        ans = max(ans, min(height[left], height[right-1])*(right-left-1))
        right -= 1
print(ans)
    