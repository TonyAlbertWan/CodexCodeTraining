def longestConsecutive(nums):
    s = set(nums)
    result = 0
    for num in s:
        if num - 1 not in s:
            tmp = 1
            i = 1
            while True:
                if num + i in s:
                    tmp += 1
                    i += 1
                else:
                    break 
            result = max(tmp, result)
    return result

# 测试示例
print(longestConsecutive([100,4,200,1,3,2]))  # 预期输出: 4
print(longestConsecutive([0,3,7,2,5,8,4,6,0,1]))  # 预期输出: 9
print(longestConsecutive([1,0,1,2]))  # 预期输出: 3
print(longestConsecutive([]))  # 预期输出: 0
print(longestConsecutive([1]))  # 预期输出: 1