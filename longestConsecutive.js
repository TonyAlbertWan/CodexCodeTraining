/**
 * @param {number[]} nums
 * @return {number}
 */
var longestConsecutive = function(nums) {
    // 步骤1: 创建哈希集合存储所有数字
    const numSet = new Set(nums);
    // 步骤2: 初始化最大长度为0
    let maxLength = 0;
    
    // 步骤3: 遍历集合中的每个数字
    for (const num of numSet) {
        // 检查是否是序列的起点（即num-1不在集合中）
        if (!numSet.has(num - 1)) {
            let currentNum = num;
            let currentLength = 1;
            
            // 步骤4: 计算连续序列的长度
            while (numSet.has(currentNum + 1)) {
                currentNum += 1;
                currentLength += 1;
            }
            
            // 步骤5: 更新最大长度
            maxLength = Math.max(maxLength, currentLength);
        }
    }
    
    return maxLength;
};

// 测试示例
console.log(longestConsecutive([100,4,200,1,3,2])); // 预期输出: 4
console.log(longestConsecutive([0,3,7,2,5,8,4,6,0,1])); // 预期输出: 9
console.log(longestConsecutive([1,0,1,2])); // 预期输出: 3
console.log(longestConsecutive([])); // 预期输出: 0
console.log(longestConsecutive([1])); // 预期输出: 1
