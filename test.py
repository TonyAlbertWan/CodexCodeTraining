nums = [0,0,0]
nums.sort()
print(nums)
ans = []
i = 0
while i < len(nums) - 2:
    if nums[i] > 0: break
    if i > 0 and nums[i] == nums[i-1]: i+=1; continue
    left, right = i + 1, len(nums) - 1
    while left < right:
        sum = nums[i] + nums[left] + nums[right]
        if sum == 0:
            ans.append([nums[i], nums[left], nums[right]])
            while left < right:
                if nums[left + 1] == nums[left]: 
                    left += 1
                else: break
            while right > left:
                if nums[right - 1] == nums[right]: 
                    right -= 1
                else: break
            left += 1
            right -= 1
        elif sum > 0:
            right -= 1
        else:
            left += 1
    i += 1
print(ans)