#!/usr/bin/env python3
"""
示例3：简单游戏集合
学习目标：掌握while循环和用户交互
"""

import random

def rock_paper_scissors():
    """石头剪刀布游戏"""
    print("\n🎮 石头剪刀布游戏")
    print("-" * 30)
    
    choices = ["石头", "剪刀", "布"]
    player_score = 0
    computer_score = 0
    rounds = 0
    
    print("游戏规则：石头胜剪刀，剪刀胜布，布胜石头")
    print("输入 'quit' 退出游戏")
    
    while True:
        print(f"\n当前比分 - 你: {player_score}, 电脑: {computer_score}")
        
        # 玩家选择
        player_choice = input("请选择 (石头/剪刀/布): ").strip()
        
        if player_choice.lower() == 'quit':
            break
        
        if player_choice not in choices:
            print("❌ 无效选择，请重试")
            continue
        
        # 电脑随机选择
        computer_choice = random.choice(choices)
        rounds += 1
        
        print(f"你选择了: {player_choice}")
        print(f"电脑选择了: {computer_choice}")
        
        # 判断胜负
        if player_choice == computer_choice:
            print("🤝 平局！")
        elif (player_choice == "石头" and computer_choice == "剪刀") or \
             (player_choice == "剪刀" and computer_choice == "布") or \
             (player_choice == "布" and computer_choice == "石头"):
            print("🎉 你赢了！")
            player_score += 1
        else:
            print("😢 你输了！")
            computer_score += 1
    
    # 游戏结束统计
    if rounds > 0:
        print(f"\n游戏结束！")
        print(f"总轮数: {rounds}")
        print(f"最终比分 - 你: {player_score}, 电脑: {computer_score}")
        
        if player_score > computer_score:
            print("🏆 恭喜你获得总胜利！")
        elif player_score < computer_score:
            print("💪 继续努力，下次一定能赢！")
        else:
            print("🤝 总体平局，势均力敌！")

def number_guessing_game():
    """数字猜测游戏"""
    print("\n🎯 数字猜测游戏")
    print("-" * 30)
    
    while True:
        # 选择难度
        print("\n请选择难度:")
        print("1. 简单 (1-50, 10次机会)")
        print("2. 中等 (1-100, 7次机会)")
        print("3. 困难 (1-200, 5次机会)")
        print("4. 返回主菜单")
        
        try:
            difficulty = int(input("请选择难度 (1-4): "))
            
            if difficulty == 4:
                break
            elif difficulty == 1:
                max_num, max_attempts = 50, 10
            elif difficulty == 2:
                max_num, max_attempts = 100, 7
            elif difficulty == 3:
                max_num, max_attempts = 200, 5
            else:
                print("❌ 无效选择")
                continue
            
            # 开始游戏
            secret_number = random.randint(1, max_num)
            attempts = 0
            
            print(f"\n我想了一个1-{max_num}之间的数字")
            print(f"你有{max_attempts}次机会猜出来！")
            
            while attempts < max_attempts:
                try:
                    guess = int(input(f"第{attempts + 1}次猜测: "))
                    attempts += 1
                    
                    if guess == secret_number:
                        print(f"🎉 恭喜你！猜对了！")
                        print(f"答案就是 {secret_number}")
                        print(f"你用了 {attempts} 次就猜对了！")
                        
                        # 评价表现
                        if attempts <= max_attempts // 3:
                            print("🌟 太厉害了！")
                        elif attempts <= max_attempts // 2:
                            print("👍 很不错！")
                        else:
                            print("😊 终于猜对了！")
                        break
                    
                    elif guess < secret_number:
                        remaining = max_attempts - attempts
                        if remaining > 0:
                            print(f"太小了！还有{remaining}次机会")
                        
                        # 给提示
                        if attempts == max_attempts // 2:
                            if secret_number <= max_num // 2:
                                print(f"💡 提示：答案在1-{max_num//2}之间")
                            else:
                                print(f"💡 提示：答案在{max_num//2+1}-{max_num}之间")
                    
                    else:
                        remaining = max_attempts - attempts
                        if remaining > 0:
                            print(f"太大了！还有{remaining}次机会")
                
                except ValueError:
                    print("❌ 请输入有效的数字！")
                    attempts -= 1
            
            else:
                print(f"😢 游戏结束！正确答案是 {secret_number}")
        
        except ValueError:
            print("❌ 请输入有效的数字！")

def simple_calculator():
    """简单计算器"""
    print("\n🧮 简单计算器")
    print("-" * 30)
    print("支持的运算：+, -, *, /, %, ** (幂运算)")
    print("输入 'quit' 退出计算器")
    
    while True:
        try:
            expression = input("\n请输入计算表达式: ").strip()
            
            if expression.lower() == 'quit':
                break
            
            # 简单的表达式验证
            allowed_chars = "0123456789+-*/%(). "
            if not all(c in allowed_chars for c in expression):
                print("❌ 表达式包含无效字符")
                continue
            
            # 计算结果
            result = eval(expression)
            print(f"结果: {expression} = {result}")
            
            # 特殊结果提示
            if isinstance(result, float) and result.is_integer():
                print(f"整数结果: {int(result)}")
            elif isinstance(result, float):
                print(f"小数结果: {result:.6f}")
        
        except ZeroDivisionError:
            print("❌ 错误：除数不能为零")
        except ValueError:
            print("❌ 错误：无效的数字")
        except SyntaxError:
            print("❌ 错误：表达式语法错误")
        except Exception as e:
            print(f"❌ 错误：{e}")

def word_guessing_game():
    """单词猜测游戏"""
    print("\n📝 单词猜测游戏")
    print("-" * 30)
    
    words = [
        "python", "programming", "computer", "keyboard", "monitor",
        "software", "hardware", "internet", "website", "database"
    ]
    
    while True:
        word = random.choice(words).upper()
        guessed_letters = set()
        wrong_guesses = 0
        max_wrong = 6
        
        print(f"\n新游戏开始！单词有 {len(word)} 个字母")
        print("猜错6次游戏结束")
        
        while wrong_guesses < max_wrong:
            # 显示当前状态
            display_word = ""
            for letter in word:
                if letter in guessed_letters:
                    display_word += letter + " "
                else:
                    display_word += "_ "
            
            print(f"\n当前单词: {display_word}")
            print(f"已猜字母: {sorted(guessed_letters)}")
            print(f"错误次数: {wrong_guesses}/{max_wrong}")
            
            # 检查是否获胜
            if all(letter in guessed_letters for letter in word):
                print(f"🎉 恭喜你！单词是: {word}")
                break
            
            # 玩家猜测
            guess = input("请猜一个字母: ").upper().strip()
            
            if len(guess) != 1 or not guess.isalpha():
                print("❌ 请输入一个字母")
                continue
            
            if guess in guessed_letters:
                print("❌ 你已经猜过这个字母了")
                continue
            
            guessed_letters.add(guess)
            
            if guess in word:
                print(f"✅ 正确！字母 '{guess}' 在单词中")
            else:
                print(f"❌ 错误！字母 '{guess}' 不在单词中")
                wrong_guesses += 1
        
        else:
            print(f"😢 游戏结束！正确单词是: {word}")
        
        # 询问是否继续
        play_again = input("\n是否继续游戏？(y/n): ").lower()
        if play_again not in ['y', 'yes', '是']:
            break

def main_menu():
    """主菜单"""
    print("🎮 简单游戏集合")
    print("=" * 40)
    
    games = {
        "1": ("石头剪刀布", rock_paper_scissors),
        "2": ("数字猜测", number_guessing_game),
        "3": ("简单计算器", simple_calculator),
        "4": ("单词猜测", word_guessing_game)
    }
    
    while True:
        print("\n请选择游戏:")
        for key, (name, _) in games.items():
            print(f"{key}. {name}")
        print("5. 退出")
        
        choice = input("\n请输入选择 (1-5): ").strip()
        
        if choice in games:
            game_name, game_function = games[choice]
            print(f"\n启动游戏: {game_name}")
            game_function()
        elif choice == "5":
            print("谢谢游戏！再见！👋")
            break
        else:
            print("❌ 无效选择，请重试")

if __name__ == "__main__":
    main_menu()