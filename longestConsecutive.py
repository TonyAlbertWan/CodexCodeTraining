def longestConsecutive(nums):
    # 步骤1: 创建哈希集合存储所有数字
    num_set = set(nums)
    # 步骤2: 初始化最大长度为0
    max_length = 0
    
    # 步骤3: 遍历集合中的每个数字
    for num in num_set:
        # 检查是否是序列的起点（即num-1不在集合中）
        if num - 1 not in num_set:
            current_num = num
            current_length = 1
            
            # 步骤4: 计算连续序列的长度
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1
            
            # 步骤5: 更新最大长度
            max_length = max(max_length, current_length)
    
    return max_length

# 测试示例
print(longestConsecutive([100,4,200,1,3,2]))  # 预期输出: 4
print(longestConsecutive([0,3,7,2,5,8,4,6,0,1]))  # 预期输出: 9
print(longestConsecutive([1,0,1,2]))  # 预期输出: 3
print(longestConsecutive([]))  # 预期输出: 0
print(longestConsecutive([1]))  # 预期输出: 1
