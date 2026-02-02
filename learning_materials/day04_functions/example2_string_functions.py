#!/usr/bin/env python3
"""
示例2：字符串处理函数
学习目标：掌握函数的参数类型和字符串操作
"""

def count_words(text):
    """
    统计文本中的单词数量
    
    参数:
        text (str): 输入文本
    
    返回:
        int: 单词数量
    """
    if not text.strip():
        return 0
    
    words = text.split()
    return len(words)

def count_characters(text, include_spaces=False):
    """
    统计字符数量
    
    参数:
        text (str): 输入文本
        include_spaces (bool): 是否包含空格
    
    返回:
        int: 字符数量
    """
    if include_spaces:
        return len(text)
    else:
        return len(text.replace(" ", ""))

def count_vowels(text):
    """
    统计元音字母数量
    
    参数:
        text (str): 输入文本
    
    返回:
        int: 元音字母数量
    """
    vowels = "aeiouAEIOU"
    count = 0
    
    for char in text:
        if char in vowels:
            count += 1
    
    return count

def reverse_text(text):
    """
    反转文本
    
    参数:
        text (str): 输入文本
    
    返回:
        str: 反转后的文本
    """
    return text[::-1]

def reverse_words(text):
    """
    反转单词顺序
    
    参数:
        text (str): 输入文本
    
    返回:
        str: 单词顺序反转后的文本
    """
    words = text.split()
    return " ".join(reversed(words))

def capitalize_words(text):
    """
    将每个单词的首字母大写
    
    参数:
        text (str): 输入文本
    
    返回:
        str: 首字母大写的文本
    """
    return text.title()

def remove_duplicates(text):
    """
    移除重复的字符（保持顺序）
    
    参数:
        text (str): 输入文本
    
    返回:
        str: 移除重复字符后的文本
    """
    seen = set()
    result = ""
    
    for char in text:
        if char not in seen:
            seen.add(char)
            result += char
    
    return result

def is_palindrome(text):
    """
    判断是否为回文
    
    参数:
        text (str): 输入文本
    
    返回:
        bool: 是否为回文
    """
    # 转换为小写并移除空格和标点
    cleaned = ""
    for char in text.lower():
        if char.isalnum():
            cleaned += char
    
    return cleaned == cleaned[::-1]

def find_longest_word(text):
    """
    找出最长的单词
    
    参数:
        text (str): 输入文本
    
    返回:
        str: 最长的单词
    """
    if not text.strip():
        return ""
    
    words = text.split()
    longest = words[0]
    
    for word in words:
        if len(word) > len(longest):
            longest = word
    
    return longest

def find_shortest_word(text):
    """
    找出最短的单词
    
    参数:
        text (str): 输入文本
    
    返回:
        str: 最短的单词
    """
    if not text.strip():
        return ""
    
    words = text.split()
    shortest = words[0]
    
    for word in words:
        if len(word) < len(shortest):
            shortest = word
    
    return shortest

def replace_word(text, old_word, new_word, case_sensitive=True):
    """
    替换单词
    
    参数:
        text (str): 输入文本
        old_word (str): 要替换的单词
        new_word (str): 新单词
        case_sensitive (bool): 是否区分大小写
    
    返回:
        str: 替换后的文本
    """
    if case_sensitive:
        return text.replace(old_word, new_word)
    else:
        # 不区分大小写的替换
        words = text.split()
        result = []
        
        for word in words:
            if word.lower() == old_word.lower():
                result.append(new_word)
            else:
                result.append(word)
        
        return " ".join(result)

def extract_numbers(text):
    """
    从文本中提取所有数字
    
    参数:
        text (str): 输入文本
    
    返回:
        list: 提取出的数字列表
    """
    numbers = []
    current_number = ""
    
    for char in text:
        if char.isdigit() or char == '.':
            current_number += char
        else:
            if current_number:
                try:
                    # 尝试转换为浮点数
                    if '.' in current_number:
                        numbers.append(float(current_number))
                    else:
                        numbers.append(int(current_number))
                except ValueError:
                    pass
                current_number = ""
    
    # 处理文本末尾的数字
    if current_number:
        try:
            if '.' in current_number:
                numbers.append(float(current_number))
            else:
                numbers.append(int(current_number))
        except ValueError:
            pass
    
    return numbers

def word_frequency(text):
    """
    统计单词频率
    
    参数:
        text (str): 输入文本
    
    返回:
        dict: 单词频率字典
    """
    if not text.strip():
        return {}
    
    # 转换为小写并分割单词
    words = text.lower().split()
    frequency = {}
    
    for word in words:
        # 移除标点符号
        clean_word = ""
        for char in word:
            if char.isalnum():
                clean_word += char
        
        if clean_word:
            frequency[clean_word] = frequency.get(clean_word, 0) + 1
    
    return frequency

def format_text(text, width=50, align="left"):
    """
    格式化文本
    
    参数:
        text (str): 输入文本
        width (int): 文本宽度
        align (str): 对齐方式 ("left", "right", "center")
    
    返回:
        str: 格式化后的文本
    """
    lines = []
    words = text.split()
    current_line = ""
    
    for word in words:
        if len(current_line + " " + word) <= width:
            if current_line:
                current_line += " " + word
            else:
                current_line = word
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    
    if current_line:
        lines.append(current_line)
    
    # 应用对齐
    formatted_lines = []
    for line in lines:
        if align == "center":
            formatted_lines.append(line.center(width))
        elif align == "right":
            formatted_lines.append(line.rjust(width))
        else:  # left
            formatted_lines.append(line.ljust(width))
    
    return "\n".join(formatted_lines)

def demo_basic_functions():
    """演示基本字符串函数"""
    print("=== 基本字符串处理 ===")
    
    text = "Hello World Python Programming"
    print(f"原文本: '{text}'")
    print(f"单词数量: {count_words(text)}")
    print(f"字符数量(不含空格): {count_characters(text)}")
    print(f"字符数量(含空格): {count_characters(text, True)}")
    print(f"元音字母数量: {count_vowels(text)}")
    print(f"反转文本: '{reverse_text(text)}'")
    print(f"反转单词顺序: '{reverse_words(text)}'")
    print(f"首字母大写: '{capitalize_words(text.lower())}'")
    print(f"移除重复字符: '{remove_duplicates(text)}'")

def demo_advanced_functions():
    """演示高级字符串函数"""
    print("\n=== 高级字符串处理 ===")
    
    text = "A man a plan a canal Panama"
    print(f"文本: '{text}'")
    print(f"是否为回文: {is_palindrome(text)}")
    
    text2 = "The quick brown fox jumps over the lazy dog"
    print(f"\n文本: '{text2}'")
    print(f"最长单词: '{find_longest_word(text2)}'")
    print(f"最短单词: '{find_shortest_word(text2)}'")
    
    # 单词替换
    replaced = replace_word(text2, "fox", "cat")
    print(f"替换后: '{replaced}'")
    
    # 提取数字
    text3 = "我有3个苹果，5个橙子，总共花了12.5元"
    numbers = extract_numbers(text3)
    print(f"\n文本: '{text3}'")
    print(f"提取的数字: {numbers}")

def demo_text_analysis():
    """演示文本分析"""
    print("\n=== 文本分析 ===")
    
    text = "Python is great. Python is powerful. Python is easy to learn."
    print(f"文本: '{text}'")
    
    # 单词频率
    freq = word_frequency(text)
    print("单词频率:")
    for word, count in sorted(freq.items(), key=lambda x: x[1], reverse=True):
        print(f"  {word}: {count}")

def demo_text_formatting():
    """演示文本格式化"""
    print("\n=== 文本格式化 ===")
    
    long_text = "Python是一种高级编程语言，它具有简洁明了的语法，强大的功能库，以及广泛的应用领域。无论是Web开发、数据分析、人工智能还是自动化脚本，Python都能胜任。"
    
    print("左对齐 (宽度30):")
    print(format_text(long_text, 30, "left"))
    
    print("\n居中对齐 (宽度30):")
    print(format_text(long_text, 30, "center"))
    
    print("\n右对齐 (宽度30):")
    print(format_text(long_text, 30, "right"))

def interactive_text_processor():
    """交互式文本处理器"""
    print("\n=== 交互式文本处理器 ===")
    
    functions = {
        "1": ("统计单词数", lambda t: f"单词数: {count_words(t)}"),
        "2": ("统计字符数", lambda t: f"字符数: {count_characters(t, True)}"),
        "3": ("反转文本", lambda t: f"反转后: {reverse_text(t)}"),
        "4": ("首字母大写", lambda t: f"大写后: {capitalize_words(t)}"),
        "5": ("检查回文", lambda t: f"是回文: {is_palindrome(t)}"),
        "6": ("找最长单词", lambda t: f"最长单词: {find_longest_word(t)}"),
        "7": ("单词频率", lambda t: f"频率: {word_frequency(t)}"),
        "8": ("提取数字", lambda t: f"数字: {extract_numbers(t)}"),
    }
    
    while True:
        print("\n请选择功能:")
        for key, (name, _) in functions.items():
            print(f"{key}. {name}")
        print("9. 退出")
        
        choice = input("请输入选择 (1-9): ").strip()
        
        if choice == "9":
            print("谢谢使用！")
            break
        
        if choice in functions:
            text = input("请输入文本: ")
            name, func = functions[choice]
            result = func(text)
            print(f"\n{name}结果: {result}")
        else:
            print("无效选择，请重试")

def main():
    """主程序"""
    print("📝 字符串处理函数库")
    print("=" * 40)
    
    # 演示各种功能
    demo_basic_functions()
    demo_advanced_functions()
    demo_text_analysis()
    demo_text_formatting()
    
    # 交互式处理器
    interactive_text_processor()

if __name__ == "__main__":
    main()
