#!/usr/bin/env python3
"""
示例2：学生信息管理

这个程序展示如何使用字典管理学生信息
"""

# 创建学生信息
student = {
    "name": "张三",
    "age": 20,
    "grade": "大二",
    "major": "计算机科学",
    "student_id": "2023001",
    "scores": {
        "数学": 95,
        "英语": 88,
        "编程": 92,
        "数据结构": 90
    }
}

print("=" * 50)
print("学生信息管理系统")
print("=" * 50)

# 显示基本信息
print("\n📋 基本信息:")
print(f"  姓名: {student['name']}")
print(f"  学号: {student['student_id']}")
print(f"  年龄: {student['age']}岁")
print(f"  年级: {student['grade']}")
print(f"  专业: {student['major']}")

# 显示成绩
print("\n📊 课程成绩:")
for subject, score in student['scores'].items():
    # 根据分数显示等级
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
    
    print(f"  {subject}: {score}分 ({grade})")

# 计算统计信息
scores = list(student['scores'].values())
total_score = sum(scores)
average_score = total_score / len(scores)
max_score = max(scores)
min_score = min(scores)

print("\n📈 成绩统计:")
print(f"  总分: {total_score}")
print(f"  平均分: {average_score:.2f}")
print(f"  最高分: {max_score}")
print(f"  最低分: {min_score}")

# 找出最高分的科目
max_subject = max(student['scores'].items(), key=lambda x: x[1])
print(f"  最好的科目: {max_subject[0]} ({max_subject[1]}分)")

# 添加新信息
print("\n➕ 添加新信息...")
student['email'] = "zhangsan@university.edu"
student['phone'] = "13800138000"
student['scores']['物理'] = 87

print("\n📋 更新后的联系方式:")
print(f"  邮箱: {student['email']}")
print(f"  电话: {student['phone']}")

print("\n📊 更新后的课程数量:")
print(f"  共 {len(student['scores'])} 门课程")

print("\n" + "=" * 50)
