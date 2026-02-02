#!/usr/bin/env python3
"""
示例3：班级成绩统计

这个程序展示如何使用列表和字典的组合管理班级数据
"""

# 班级学生成绩数据
students = [
    {"name": "张三", "score": 95, "gender": "男"},
    {"name": "李四", "score": 88, "gender": "女"},
    {"name": "王五", "score": 92, "gender": "男"},
    {"name": "赵六", "score": 85, "gender": "女"},
    {"name": "钱七", "score": 78, "gender": "男"},
    {"name": "孙八", "score": 91, "gender": "女"}
]

print("=" * 50)
print("班级成绩统计系统")
print("=" * 50)

# 显示所有学生成绩
print("\n📋 学生成绩表:")
print(f"{'序号':<6}{'姓名':<10}{'性别':<6}{'成绩':<6}{'等级':<8}")
print("-" * 50)

for i, student in enumerate(students, 1):
    # 判断等级
    score = student['score']
    if score >= 90:
        grade = "优秀"
    elif score >= 80:
        grade = "良好"
    elif score >= 70:
        grade = "中等"
    elif score >= 60:
        grade = "及格"
    else:
        grade = "不及格"
    
    print(f"{i:<6}{student['name']:<10}{student['gender']:<6}{score:<6}{grade:<8}")

# 统计信息
scores = [s['score'] for s in students]
total_students = len(students)
total_score = sum(scores)
average_score = total_score / total_students
max_score = max(scores)
min_score = min(scores)

print("\n" + "=" * 50)
print("📊 统计信息")
print("=" * 50)
print(f"总人数: {total_students}")
print(f"总分: {total_score}")
print(f"平均分: {average_score:.2f}")
print(f"最高分: {max_score}")
print(f"最低分: {min_score}")

# 找出最高分和最低分的学生
top_student = max(students, key=lambda s: s['score'])
bottom_student = min(students, key=lambda s: s['score'])

print(f"\n🏆 最高分学生: {top_student['name']} ({top_student['score']}分)")
print(f"📉 最低分学生: {bottom_student['name']} ({bottom_student['score']}分)")

# 按分数排序
sorted_students = sorted(students, key=lambda s: s['score'], reverse=True)

print("\n📈 成绩排名:")
for i, student in enumerate(sorted_students, 1):
    print(f"  {i}. {student['name']}: {student['score']}分")

# 统计各等级人数
excellent = sum(1 for s in students if s['score'] >= 90)
good = sum(1 for s in students if 80 <= s['score'] < 90)
medium = sum(1 for s in students if 70 <= s['score'] < 80)
pass_count = sum(1 for s in students if 60 <= s['score'] < 70)
fail = sum(1 for s in students if s['score'] < 60)

print("\n📊 等级分布:")
print(f"  优秀 (≥90): {excellent}人 ({excellent/total_students*100:.1f}%)")
print(f"  良好 (80-89): {good}人 ({good/total_students*100:.1f}%)")
print(f"  中等 (70-79): {medium}人 ({medium/total_students*100:.1f}%)")
print(f"  及格 (60-69): {pass_count}人 ({pass_count/total_students*100:.1f}%)")
print(f"  不及格 (<60): {fail}人 ({fail/total_students*100:.1f}%)")

# 按性别统计
male_students = [s for s in students if s['gender'] == '男']
female_students = [s for s in students if s['gender'] == '女']

male_avg = sum(s['score'] for s in male_students) / len(male_students)
female_avg = sum(s['score'] for s in female_students) / len(female_students)

print("\n👥 性别统计:")
print(f"  男生: {len(male_students)}人, 平均分: {male_avg:.2f}")
print(f"  女生: {len(female_students)}人, 平均分: {female_avg:.2f}")

print("\n" + "=" * 50)
