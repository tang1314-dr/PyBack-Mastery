#!/usr/bin/env python3
"""
示例3：数据处理函数
学习目标：掌握函数的高级用法和数据处理
"""

def find_max(numbers):
    """
    找出列表中的最大值
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 最大值，空列表返回None
    """
    if not numbers:
        return None
    
    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    
    return max_value

def find_min(numbers):
    """
    找出列表中的最小值
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 最小值，空列表返回None
    """
    if not numbers:
        return None
    
    min_value = numbers[0]
    for num in numbers:
        if num < min_value:
            min_value = num
    
    return min_value

def calculate_average(numbers):
    """
    计算平均值
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 平均值，空列表返回None
    """
    if not numbers:
        return None
    
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    """
    计算中位数
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 中位数，空列表返回None
    """
    if not numbers:
        return None
    
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    
    if n % 2 == 0:
        # 偶数个数字，取中间两个的平均值
        return (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
    else:
        # 奇数个数字，取中间的数字
        return sorted_numbers[n//2]

def calculate_mode(numbers):
    """
    计算众数（出现次数最多的数）
    
    参数:
        numbers (list): 数字列表
    
    返回:
        list: 众数列表（可能有多个）
    """
    if not numbers:
        return []
    
    # 统计每个数字的出现次数
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    
    # 找出最大频率
    max_frequency = max(frequency.values())
    
    # 找出所有具有最大频率的数字
    modes = [num for num, freq in frequency.items() if freq == max_frequency]
    
    return modes

def calculate_range(numbers):
    """
    计算数据范围（最大值 - 最小值）
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 数据范围，空列表返回None
    """
    if not numbers:
        return None
    
    return find_max(numbers) - find_min(numbers)

def calculate_variance(numbers):
    """
    计算方差
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 方差，空列表返回None
    """
    if not numbers:
        return None
    
    mean = calculate_average(numbers)
    variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
    
    return variance

def calculate_standard_deviation(numbers):
    """
    计算标准差
    
    参数:
        numbers (list): 数字列表
    
    返回:
        float or None: 标准差，空列表返回None
    """
    variance = calculate_variance(numbers)
    if variance is None:
        return None
    
    return variance ** 0.5

def filter_even(numbers):
    """
    筛选偶数
    
    参数:
        numbers (list): 数字列表
    
    返回:
        list: 偶数列表
    """
    even_numbers = []
    for num in numbers:
        if isinstance(num, (int, float)) and num % 2 == 0:
            even_numbers.append(num)
    
    return even_numbers

def filter_odd(numbers):
    """
    筛选奇数
    
    参数:
        numbers (list): 数字列表
    
    返回:
        list: 奇数列表
    """
    odd_numbers = []
    for num in numbers:
        if isinstance(num, (int, float)) and num % 2 != 0:
            odd_numbers.append(num)
    
    return odd_numbers

def filter_positive(numbers):
    """
    筛选正数
    
    参数:
        numbers (list): 数字列表
    
    返回:
        list: 正数列表
    """
    return [num for num in numbers if num > 0]

def filter_negative(numbers):
    """
    筛选负数
    
    参数:
        numbers (list): 数字列表
    
    返回:
        list: 负数列表
    """
    return [num for num in numbers if num < 0]

def remove_duplicates(data):
    """
    移除列表中的重复元素（保持顺序）
    
    参数:
        data (list): 输入列表
    
    返回:
        list: 去重后的列表
    """
    unique_data = []
    seen = set()
    
    for item in data:
        if item not in seen:
            seen.add(item)
            unique_data.append(item)
    
    return unique_data

def merge_lists(*lists):
    """
    合并多个列表
    
    参数:
        *lists: 可变数量的列表
    
    返回:
        list: 合并后的列表
    """
    merged = []
    for lst in lists:
        merged.extend(lst)
    
    return merged

def find_common_elements(list1, list2):
    """
    找出两个列表的共同元素
    
    参数:
        list1 (list): 第一个列表
        list2 (list): 第二个列表
    
    返回:
        list: 共同元素列表
    """
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    
    return common

def find_unique_elements(list1, list2):
    """
    找出两个列表中的唯一元素（只在一个列表中出现）
    
    参数:
        list1 (list): 第一个列表
        list2 (list): 第二个列表
    
    返回:
        tuple: (只在list1中的元素, 只在list2中的元素)
    """
    only_in_list1 = [item for item in list1 if item not in list2]
    only_in_list2 = [item for item in list2 if item not in list1]
    
    return remove_duplicates(only_in_list1), remove_duplicates(only_in_list2)

def group_by_condition(data, condition_func):
    """
    根据条件函数对数据进行分组
    
    参数:
        data (list): 输入数据
        condition_func (function): 条件函数，返回True或False
    
    返回:
        tuple: (满足条件的元素, 不满足条件的元素)
    """
    true_group = []
    false_group = []
    
    for item in data:
        if condition_func(item):
            true_group.append(item)
        else:
            false_group.append(item)
    
    return true_group, false_group

def sort_data(data, reverse=False, key_func=None):
    """
    对数据进行排序
    
    参数:
        data (list): 输入数据
        reverse (bool): 是否降序排列
        key_func (function): 排序键函数
    
    返回:
        list: 排序后的数据
    """
    if key_func:
        return sorted(data, key=key_func, reverse=reverse)
    else:
        return sorted(data, reverse=reverse)

def analyze_data(numbers):
    """
    综合分析数据
    
    参数:
        numbers (list): 数字列表
    
    返回:
        dict: 分析结果字典
    """
    if not numbers:
        return {"error": "空数据集"}
    
    analysis = {
        "count": len(numbers),
        "sum": sum(numbers),
        "min": find_min(numbers),
        "max": find_max(numbers),
        "range": calculate_range(numbers),
        "mean": calculate_average(numbers),
        "median": calculate_median(numbers),
        "mode": calculate_mode(numbers),
        "variance": calculate_variance(numbers),
        "std_dev": calculate_standard_deviation(numbers),
        "positive_count": len(filter_positive(numbers)),
        "negative_count": len(filter_negative(numbers)),
        "zero_count": numbers.count(0),
        "even_count": len(filter_even(numbers)),
        "odd_count": len(filter_odd(numbers))
    }
    
    return analysis

def demo_basic_statistics():
    """演示基本统计函数"""
    print("=== 基本统计分析 ===")
    
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 5, 3]
    print(f"数据: {data}")
    print(f"最大值: {find_max(data)}")
    print(f"最小值: {find_min(data)}")
    print(f"平均值: {calculate_average(data):.2f}")
    print(f"中位数: {calculate_median(data)}")
    print(f"众数: {calculate_mode(data)}")
    print(f"范围: {calculate_range(data)}")
    print(f"方差: {calculate_variance(data):.2f}")
    print(f"标准差: {calculate_standard_deviation(data):.2f}")

def demo_data_filtering():
    """演示数据筛选"""
    print("\n=== 数据筛选 ===")
    
    data = [-5, -2, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"原数据: {data}")
    print(f"偶数: {filter_even(data)}")
    print(f"奇数: {filter_odd(data)}")
    print(f"正数: {filter_positive(data)}")
    print(f"负数: {filter_negative(data)}")

def demo_list_operations():
    """演示列表操作"""
    print("\n=== 列表操作 ===")
    
    list1 = [1, 2, 3, 4, 5, 3, 2]
    list2 = [3, 4, 5, 6, 7, 8]
    list3 = [9, 10, 11]
    
    print(f"列表1: {list1}")
    print(f"列表2: {list2}")
    print(f"列表3: {list3}")
    
    print(f"列表1去重: {remove_duplicates(list1)}")
    print(f"合并所有列表: {merge_lists(list1, list2, list3)}")
    print(f"共同元素: {find_common_elements(list1, list2)}")
    
    unique1, unique2 = find_unique_elements(list1, list2)
    print(f"只在列表1中: {unique1}")
    print(f"只在列表2中: {unique2}")

def demo_advanced_operations():
    """演示高级操作"""
    print("\n=== 高级数据操作 ===")
    
    data = [1, 15, 3, 22, 5, 18, 7, 12, 9, 25]
    print(f"原数据: {data}")
    
    # 按条件分组
    large, small = group_by_condition(data, lambda x: x > 10)
    print(f"大于10: {large}")
    print(f"小于等于10: {small}")
    
    # 排序
    print(f"升序排列: {sort_data(data)}")
    print(f"降序排列: {sort_data(data, reverse=True)}")
    
    # 按绝对值排序
    mixed_data = [-5, 3, -2, 8, -1, 6]
    print(f"混合数据: {mixed_data}")
    print(f"按绝对值排序: {sort_data(mixed_data, key_func=abs)}")

def demo_comprehensive_analysis():
    """演示综合数据分析"""
    print("\n=== 综合数据分析 ===")
    
    # 模拟学生成绩数据
    scores = [85, 92, 78, 96, 88, 75, 91, 83, 87, 94, 79, 89, 92, 86, 90]
    print(f"学生成绩: {scores}")
    
    analysis = analyze_data(scores)
    print("\n分析结果:")
    print(f"  学生人数: {analysis['count']}")
    print(f"  总分: {analysis['sum']}")
    print(f"  最高分: {analysis['max']}")
    print(f"  最低分: {analysis['min']}")
    print(f"  分数范围: {analysis['range']}")
    print(f"  平均分: {analysis['mean']:.2f}")
    print(f"  中位数: {analysis['median']}")
    print(f"  众数: {analysis['mode']}")
    print(f"  标准差: {analysis['std_dev']:.2f}")

def interactive_data_analyzer():
    """交互式数据分析器"""
    print("\n=== 交互式数据分析器 ===")
    
    while True:
        print("\n请选择功能:")
        print("1. 输入数据并分析")
        print("2. 使用示例数据")
        print("3. 退出")
        
        choice = input("请输入选择 (1-3): ").strip()
        
        if choice == "3":
            print("谢谢使用！")
            break
        
        elif choice == "1":
            try:
                data_input = input("请输入数字（用空格分隔）: ")
                data = [float(x) for x in data_input.split()]
                
                if data:
                    analysis = analyze_data(data)
                    print("\n分析结果:")
                    for key, value in analysis.items():
                        if isinstance(value, float):
                            print(f"  {key}: {value:.2f}")
                        else:
                            print(f"  {key}: {value}")
                else:
                    print("没有输入有效数据")
            
            except ValueError:
                print("输入格式错误，请输入有效的数字")
        
        elif choice == "2":
            # 使用示例数据
            import random
            data = [random.randint(1, 100) for _ in range(20)]
            print(f"示例数据: {data}")
            
            analysis = analyze_data(data)
            print("\n分析结果:")
            for key, value in analysis.items():
                if isinstance(value, float):
                    print(f"  {key}: {value:.2f}")
                else:
                    print(f"  {key}: {value}")
        
        else:
            print("无效选择，请重试")

def main():
    """主程序"""
    print("📊 数据处理函数库")
    print("=" * 40)
    
    # 演示各种功能
    demo_basic_statistics()
    demo_data_filtering()
    demo_list_operations()
    demo_advanced_operations()
    demo_comprehensive_analysis()
    
    # 交互式分析器
    interactive_data_analyzer()

if __name__ == "__main__":
    main()
