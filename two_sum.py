def twoSum(nums, target):
    # 创建一个字典来存储元素和它们的下标
    num_dict = {}
    # 遍历数组，将元素和下标存入字典
    for i, num in enumerate(nums):
        num_dict[num] = i
    # 再次遍历数组，计算差值并查找
    for i, num in enumerate(nums):
        y = target - num
        if y in num_dict and num_dict[y] != i:
            return [i, num_dict[y]]

# 测试示例
print(twoSum([2,7,11,15], 9))  # 输出: [0, 1]
print(twoSum([3,2,4], 6))      # 输出: [1, 2]
print(twoSum([3,3], 6))        # 输出: [0, 1]