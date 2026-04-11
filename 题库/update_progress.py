import json
import os

# 进度跟踪文件路径
PROGRESS_FILE = '进度跟踪.json'

# 加载进度数据
def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        print("进度跟踪文件不存在，请先初始化")
        return None

# 保存进度数据
def save_progress(data):
    with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 更新题目状态
def update_status(question_name, status):
    data = load_progress()
    if not data:
        return
    
    # 遍历所有难度类别
    for difficulty in data['题目状态']:
        if question_name in data['题目状态'][difficulty]:
            old_status = data['题目状态'][difficulty][question_name]
            data['题目状态'][difficulty][question_name] = status
            
            # 更新统计信息
            if old_status == '已完成':
                data['已完成'] -= 1
            elif old_status == '错题':
                data['错题'] -= 1
            else:
                data['未完成'] -= 1
            
            if status == '已完成':
                data['已完成'] += 1
            elif status == '错题':
                data['错题'] += 1
            else:
                data['未完成'] += 1
            
            save_progress(data)
            print(f"已更新题目 '{question_name}' 的状态为 '{status}'")
            return
    
    print(f"未找到题目 '{question_name}'")

# 生成进度报告
def generate_report():
    data = load_progress()
    if not data:
        return
    
    print("===== 刷题进度报告 =====")
    print(f"总题数: {data['总题数']}")
    print(f"已完成: {data['已完成']} ({data['已完成']/data['总题数']*100:.1f}%)")
    print(f"未完成: {data['未完成']} ({data['未完成']/data['总题数']*100:.1f}%)")
    print(f"错题: {data['错题']} ({data['错题']/data['总题数']*100:.1f}%)")
    print()
    
    for difficulty in data['题目状态']:
        print(f"{difficulty}:")
        completed = 0
        total = len(data['题目状态'][difficulty])
        for question, status in data['题目状态'][difficulty].items():
            if status == '已完成':
                completed += 1
        print(f"  已完成: {completed}/{total} ({completed/total*100:.1f}%)")
        print()

# 主函数
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) == 1:
        generate_report()
    elif len(sys.argv) == 3:
        question_name = sys.argv[1]
        status = sys.argv[2]
        if status not in ['已完成', '未完成', '错题']:
            print("状态必须是 '已完成'、'未完成' 或 '错题'")
        else:
            update_status(question_name, status)
    else:
        print("用法:")
        print("  python update_progress.py  # 生成进度报告")
        print("  python update_progress.py <题目名称> <状态>  # 更新题目状态")
        print("  例如: python update_progress.py '1.两数之和' 已完成")
