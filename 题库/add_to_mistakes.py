import os
from datetime import datetime

# 错题本文件路径
MISTAKES_FILE = '错题本.md'

# 添加错题信息
def add_mistake(question_name, error_reason, new_knowledge):
    # 检查错题本文件是否存在
    if not os.path.exists(MISTAKES_FILE):
        print("错题本文件不存在，请先初始化")
        return
    
    # 读取错题本内容
    with open(MISTAKES_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 找到错题记录表格的位置
    table_start = content.find('## 错题记录')
    if table_start == -1:
        print("错题本格式错误，未找到错题记录表格")
        return
    
    # 找到表格的结束位置（下一个标题）
    table_end = content.find('## 新学知识点汇总', table_start)
    if table_end == -1:
        table_end = len(content)
    
    # 提取表格内容
    table_content = content[table_start:table_end]
    
    # 检查题目是否已存在
    if question_name in table_content:
        print(f"题目 '{question_name}' 已存在于错题本中")
        return
    
    # 获取当前日期
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    # 构建新的表格行
    new_row = f"| {question_name} | {error_reason} | {new_knowledge} | 1 | {current_date} |\n"
    
    # 找到表格的最后一行（在第二个|之后插入）
    table_lines = table_content.split('\n')
    insert_position = 2  # 跳过标题和表头
    while insert_position < len(table_lines) and table_lines[insert_position].strip().startswith('|'):
        insert_position += 1
    
    # 插入新行
    table_lines.insert(insert_position, new_row)
    new_table_content = '\n'.join(table_lines)
    
    # 替换原表格内容
    new_content = content.replace(table_content, new_table_content)
    
    # 更新新学知识点汇总
    if new_knowledge:
        knowledge_start = new_content.find('## 新学知识点汇总')
        if knowledge_start != -1:
            # 简单处理：如果知识点不存在则添加
            if new_knowledge not in new_content[knowledge_start:]:
                # 找到算法部分
                algorithm_start = new_content.find('### 算法', knowledge_start)
                if algorithm_start != -1:
                    # 找到算法部分的结束位置
                    algorithm_end = new_content.find('###', algorithm_start + 4)
                    if algorithm_end == -1:
                        algorithm_end = len(new_content)
                    # 插入新知识点
                    new_content = new_content[:algorithm_start + 5] + f"\n- {new_knowledge}" + new_content[algorithm_start + 5:]
    
    # 保存更新后的内容
    with open(MISTAKES_FILE, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"已将题目 '{question_name}' 添加到错题本")

# 主函数
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) == 4:
        question_name = sys.argv[1]
        error_reason = sys.argv[2]
        new_knowledge = sys.argv[3]
        add_mistake(question_name, error_reason, new_knowledge)
    else:
        print("用法:")
        print("  python add_to_mistakes.py <题目名称> <错误原因> <新学知识点>")
        print("  例如: python add_to_mistakes.py '1.两数之和' '哈希表使用不熟练' '哈希表查找时间复杂度O(1)'")
