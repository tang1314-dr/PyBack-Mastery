#!/usr/bin/env python3
"""
示例1：成绩等级计算器
学习目标：掌握if/elif/else条件语句的使用
"""

def get_grade(score):
    """根据分数返回等级"""
    if score >= 90:
        return "A (优秀)"
    elif score >= 80:
        return "B (良好)"
    elif score >= 70:
        return "C (中等)"
    elif score >= 60:
        return "D (及格)"
    else:
        return "F (不及格)"

def get_comment(score):
    """根据分数给出评语"""
    if score >= 95:
        return "太棒了！继续保持！"
    elif score >= 85:
        return "很不错，再接再厉！"
    elif score >= 75:
        return "还可以，继续努力！"
    elif score >= 60:
        return "刚好及格，需要加油！"
    else:
        return "需要更加努力学习！"

def main():
    """主程序"""
    print("=== 成绩等级计算器 ===")
    
    # 测试数据
    students = [
        {"name": "张三", "score": 95},
        {"name": "李四", "score": 82},
        {"name": "王五", "score": 67},
        {"name": "赵六", "score": 45},
        {"name": "钱七", "score": 88}
    ]
    
    print("\n班级成绩报告：")
    print("-" * 50)
    
    total_score = 0
    pass_count = 0
    
    for student in students:
        name = student["name"]
        score = student["score"]
        grade = get_grade(score)
        comment = get_comment(score)
        
        print(f"{name:6} | {score:3}分 | {grade:8} | {comment}")
        
        total_score += score
        if score >= 60:
            pass_count += 1
    
    print("-" * 50)
    
    # 统计信息
    average = total_score / len(students)
    pass_rate = (pass_count / len(students)) * 100
    
    print(f"\n班级统计：")
    print(f"平均分：{average:.1f}")
    print(f"及格率：{pass_rate:.1f}%")
    print(f"及格人数：{pass_count}/{len(students)}")
    
    # 根据班级平均分给出建议
    if average >= 85:
        print("🎉 班级整体表现优秀！")
    elif average >= 75:
        print("👍 班级整体表现良好！")
    elif average >= 65:
        print("📚 班级需要继续努力！")
    else:
        print("⚠️  班级需要重点关注！")

if __name__ == "__main__":
    main()