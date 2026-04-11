import requests
from bs4 import BeautifulSoup
import os
import json

# 题目列表
QUESTIONS = {
    "简单题": [
        "1.两数之和", "20.有效的括号", "21.合并两个有序链表", "70.爬楼梯", "94.二叉树的中序遍历",
        "101.对称二叉树", "104.二叉树的最大深度", "121.买卖股票的最佳时机", "136.只出现一次的数字",
        "141.环形链表", "160.相交链表", "206.反转链表", "226.翻转二叉树", "234.回文链表",
        "283.移动零", "338.比特位计数", "448.找到所有数组中消失的数字", "461.汉明距离",
        "543.二叉树的直径", "617.合并二叉树"
    ],
    "中等题": [
        "2.两数相加", "3.无重复字符的最长子串", "5.最长回文子串", "11.盛最多水的容器", "15.三数之和",
        "17.电话号码的字母组合", "19.删除链表的倒数第 N 个结点", "22.括号生成", "24.两两交换链表中的节点",
        "31.下一个排列", "33.搜索旋转排序数组", "34.在排序数组中查找元素的第一个和最后一个位置", "35.搜索插入位置",
        "39.组合总和", "42.接雨水", "46.全排列", "48.旋转图像", "49.字母异位词分组", "53.最大子数组和",
        "55.跳跃游戏", "56.合并区间", "62.不同路径", "64.最小路径和", "72.编辑距离", "75.颜色分类",
        "78.子集", "79.单词搜索", "98.验证二叉搜索树", "102.二叉树的层序遍历", "105.从前序与中序遍历序列构造二叉树",
        "114.二叉树展开为链表", "128.最长连续序列", "139.单词拆分", "142.环形链表 II", "146.LRU 缓存",
        "148.排序链表", "152.乘积最大子数组", "155.最小栈", "198.打家劫舍", "200.岛屿数量",
        "207.课程表", "208.实现 Trie (前缀树)", "215.数组中的第K个最大元素", "221.最大正方形",
        "236.二叉树的最近公共祖先", "238.除自身以外数组的乘积", "240.搜索二维矩阵 II", "279.完全平方数",
        "287.寻找重复数", "300.最长递增子序列", "309.买卖股票的最佳时机含冷冻期", "322.零钱兑换",
        "337.打家劫舍 III", "347.前 K 个高频元素", "394.字符串解码", "399.除法求值", "406.根据身高重建队列",
        "416.分割等和子集", "437.路径总和 III", "438.找到字符串中所有字母异位词", "494.目标和",
        "538.把二叉搜索树转换为累加树", "560.和为 K 的子数组", "581.最短无序连续子数组", "621.任务调度器",
        "647.回文子串", "739.每日温度"
    ],
    "困难题": [
        "4.寻找两个正序数组的中位数", "10.正则表达式匹配", "23.合并 K 个升序链表", "32.最长有效括号",
        "41.缺失的第一个正数", "76.最小覆盖子串", "84.柱状图中最大的矩形", "85.最大矩形",
        "124.二叉树中的最大路径和", "239.滑动窗口最大值", "297.二叉树的序列化与反序列化",
        "301.删除无效的括号", "312.戳气球", "51.N 皇后"
    ]
}

# 获取题目信息
def fetch_question_info(question_id, question_name):
    url = f"https://leetcode.cn/problems/{question_name.lower().replace(' ', '-')}/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 提取题目描述
        description = soup.find('div', class_='_1l1MA')
        if description:
            description_text = description.get_text(separator='\n').strip()
        else:
            description_text = "题目描述获取失败"
        
        # 提取示例
        examples = soup.find_all('div', class_='example')
        examples_text = []
        for example in examples:
            examples_text.append(example.get_text(separator='\n').strip())
        examples_text = '\n\n'.join(examples_text)
        
        # 提取提示
        hints = soup.find('div', class_='hints')
        if hints:
            hints_text = hints.get_text(separator='\n').strip()
        else:
            hints_text = ""
        
        return {
            "id": question_id,
            "name": question_name,
            "description": description_text,
            "examples": examples_text,
            "hints": hints_text
        }
    except Exception as e:
        print(f"获取题目 {question_name} 信息失败: {str(e)}")
        return {
            "id": question_id,
            "name": question_name,
            "description": "题目描述获取失败",
            "examples": "",
            "hints": ""
        }

# 保存题目信息到文件
def save_question_info(difficulty, question_info):
    # 创建文件路径
    file_name = f"{question_info['id']}.{question_info['name'].split('.')[1]}.md"
    file_path = os.path.join(difficulty, file_name)
    
    # 读取模板
    with open('题目模板.md', 'r', encoding='utf-8') as f:
        template = f.read()
    
    # 替换模板内容
    content = template.replace('[题号]', question_info['id'])
    content = content.replace('题目名称', question_info['name'].split('.')[1])
    content = content.replace('## 题目描述\n\n', f"## 题目描述\n\n{question_info['description']}\n\n")
    content = content.replace('## 示例\n\n', f"## 示例\n\n{question_info['examples']}\n\n")
    content = content.replace('## 提示\n\n', f"## 提示\n\n{question_info['hints']}\n\n")
    
    # 保存文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"已保存题目: {question_info['name']}")

# 主函数
def main():
    print("开始获取LeetCode题目信息...")
    for difficulty, questions in QUESTIONS.items():
        print(f"\n正在获取 {difficulty} 的题目信息...")
        print(f"该难度共有 {len(questions)} 道题目")
        for i, question in enumerate(questions):
            print(f"\n获取第 {i+1} 道题目: {question}")
            question_id = question.split('.')[0]
            question_name = question.split('.')[1]
            print(f"题目ID: {question_id}, 题目名称: {question_name}")
            question_info = fetch_question_info(question_id, question_name)
            print(f"获取结果: {question_info}")
            save_question_info(difficulty, question_info)
            print(f"已保存题目: {question}")
    print("\n所有题目信息获取完成！")

if __name__ == "__main__":
    main()
