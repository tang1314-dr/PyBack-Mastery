#!/usr/bin/env python3
"""
第3天项目：猜数字游戏（完整版）
学习目标：综合运用条件语句、循环和用户交互
"""

import random
import time
import json
import os

class GuessNumberGame:
    """猜数字游戏类"""
    
    def __init__(self):
        self.stats_file = "game_stats.json"
        self.stats = self.load_stats()
    
    def load_stats(self):
        """加载游戏统计数据"""
        if os.path.exists(self.stats_file):
            try:
                with open(self.stats_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        
        return {
            "games_played": 0,
            "games_won": 0,
            "best_scores": {
                "easy": None,
                "medium": None,
                "hard": None
            },
            "total_time": 0
        }
    
    def save_stats(self):
        """保存游戏统计数据"""
        try:
            with open(self.stats_file, 'w', encoding='utf-8') as f:
                json.dump(self.stats, f, indent=2, ensure_ascii=False)
        except:
            print("⚠️ 无法保存统计数据")
    
    def get_difficulty_settings(self):
        """获取难度设置"""
        print("\n请选择游戏难度:")
        print("1. 🟢 简单 (1-50, 10次机会)")
        print("2. 🟡 中等 (1-100, 7次机会)")
        print("3. 🔴 困难 (1-200, 5次机会)")
        print("4. 🎯 自定义")
        print("5. 返回主菜单")
        
        while True:
            try:
                choice = int(input("请选择 (1-5): "))
                
                if choice == 1:
                    return 50, 10, "easy", "简单"
                elif choice == 2:
                    return 100, 7, "medium", "中等"
                elif choice == 3:
                    return 200, 5, "hard", "困难"
                elif choice == 4:
                    return self.custom_difficulty()
                elif choice == 5:
                    return None, None, None, None
                else:
                    print("❌ 请输入1-5之间的数字")
            
            except ValueError:
                print("❌ 请输入有效的数字")
    
    def custom_difficulty(self):
        """自定义难度"""
        print("\n🎯 自定义难度设置")
        
        while True:
            try:
                max_num = int(input("请输入数字范围上限 (10-1000): "))
                if 10 <= max_num <= 1000:
                    break
                else:
                    print("❌ 范围必须在10-1000之间")
            except ValueError:
                print("❌ 请输入有效的数字")
        
        while True:
            try:
                max_attempts = int(input("请输入最大尝试次数 (3-20): "))
                if 3 <= max_attempts <= 20:
                    break
                else:
                    print("❌ 尝试次数必须在3-20之间")
            except ValueError:
                print("❌ 请输入有效的数字")
        
        return max_num, max_attempts, "custom", "自定义"
    
    def play_single_game(self, max_num, max_attempts, difficulty, difficulty_name):
        """进行一局游戏"""
        secret_number = random.randint(1, max_num)
        attempts = 0
        start_time = time.time()
        
        print(f"\n🎮 开始游戏！难度：{difficulty_name}")
        print(f"我想了一个1-{max_num}之间的数字")
        print(f"你有{max_attempts}次机会猜出来！")
        print("💡 输入 'hint' 获取提示，输入 'quit' 退出游戏")
        
        hint_used = False
        
        while attempts < max_attempts:
            try:
                user_input = input(f"\n第{attempts + 1}次猜测: ").strip().lower()
                
                if user_input == 'quit':
                    print("游戏退出")
                    return False
                
                if user_input == 'hint' and not hint_used:
                    self.give_hint(secret_number, max_num)
                    hint_used = True
                    continue
                elif user_input == 'hint' and hint_used:
                    print("💡 你已经使用过提示了")
                    continue
                
                guess = int(user_input)
                
                if guess < 1 or guess > max_num:
                    print(f"❌ 请输入1-{max_num}之间的数字")
                    continue
                
                attempts += 1
                
                if guess == secret_number:
                    end_time = time.time()
                    game_time = end_time - start_time
                    
                    print(f"\n🎉 恭喜你！猜对了！")
                    print(f"正确答案: {secret_number}")
                    print(f"用时: {game_time:.1f}秒")
                    print(f"尝试次数: {attempts}")
                    
                    # 计算得分
                    score = self.calculate_score(attempts, max_attempts, game_time, hint_used)
                    print(f"本局得分: {score}")
                    
                    # 更新统计
                    self.update_stats(True, attempts, difficulty, game_time)
                    
                    # 评价表现
                    self.evaluate_performance(attempts, max_attempts, hint_used)
                    
                    return True
                
                elif guess < secret_number:
                    remaining = max_attempts - attempts
                    if remaining > 0:
                        print(f"📈 太小了！还有{remaining}次机会")
                        self.give_range_hint(guess, secret_number, max_num, "small")
                    
                else:
                    remaining = max_attempts - attempts
                    if remaining > 0:
                        print(f"📉 太大了！还有{remaining}次机会")
                        self.give_range_hint(guess, secret_number, max_num, "big")
                
                # 中途提示
                if attempts == max_attempts // 2:
                    print("💡 输入 'hint' 可以获取一次提示")
            
            except ValueError:
                print("❌ 请输入有效的数字！")
        
        # 游戏失败
        print(f"\n😢 游戏结束！正确答案是 {secret_number}")
        self.update_stats(False, max_attempts, difficulty, 0)
        return False
    
    def give_hint(self, secret_number, max_num):
        """给出提示"""
        if secret_number <= max_num // 3:
            print(f"💡 提示：答案在较小的范围内 (1-{max_num//3})")
        elif secret_number <= max_num * 2 // 3:
            print(f"💡 提示：答案在中等范围内 ({max_num//3+1}-{max_num*2//3})")
        else:
            print(f"💡 提示：答案在较大的范围内 ({max_num*2//3+1}-{max_num})")
    
    def give_range_hint(self, guess, secret_number, max_num, direction):
        """给出范围提示"""
        diff = abs(guess - secret_number)
        
        if diff <= max_num * 0.05:  # 5%以内
            print("🔥 非常接近了！")
        elif diff <= max_num * 0.1:  # 10%以内
            print("🌡️ 很接近了！")
        elif diff <= max_num * 0.2:  # 20%以内
            print("👍 比较接近")
        else:
            print("❄️ 还差得远")
    
    def calculate_score(self, attempts, max_attempts, game_time, hint_used):
        """计算得分"""
        base_score = 1000
        
        # 根据尝试次数扣分
        attempt_penalty = (attempts - 1) * 100
        
        # 根据用时扣分
        time_penalty = min(int(game_time), 300)  # 最多扣300分
        
        # 使用提示扣分
        hint_penalty = 200 if hint_used else 0
        
        score = max(0, base_score - attempt_penalty - time_penalty - hint_penalty)
        return score
    
    def evaluate_performance(self, attempts, max_attempts, hint_used):
        """评价表现"""
        if attempts == 1:
            print("🌟 一次就猜对了！你是天才！")
        elif attempts <= max_attempts // 3:
            print("🎯 太厉害了！运气和实力并存！")
        elif attempts <= max_attempts // 2:
            print("👍 很不错的表现！")
        elif attempts <= max_attempts * 2 // 3:
            print("😊 还可以，继续努力！")
        else:
            print("💪 虽然用了很多次，但最终还是成功了！")
        
        if hint_used:
            print("💡 使用了提示，下次试试不用提示挑战自己！")
    
    def update_stats(self, won, attempts, difficulty, game_time):
        """更新统计数据"""
        self.stats["games_played"] += 1
        if won:
            self.stats["games_won"] += 1
            self.stats["total_time"] += game_time
            
            # 更新最佳成绩
            if difficulty in self.stats["best_scores"]:
                current_best = self.stats["best_scores"][difficulty]
                if current_best is None or attempts < current_best:
                    self.stats["best_scores"][difficulty] = attempts
                    print("🏆 新纪录！")
    
    def show_statistics(self):
        """显示统计信息"""
        print("\n📊 游戏统计")
        print("=" * 40)
        
        total_games = self.stats["games_played"]
        won_games = self.stats["games_won"]
        
        if total_games == 0:
            print("还没有游戏记录")
            return
        
        win_rate = (won_games / total_games) * 100
        avg_time = self.stats["total_time"] / max(won_games, 1)
        
        print(f"总游戏次数: {total_games}")
        print(f"获胜次数: {won_games}")
        print(f"胜率: {win_rate:.1f}%")
        print(f"平均用时: {avg_time:.1f}秒")
        
        print("\n🏆 最佳成绩:")
        difficulties = {
            "easy": "简单",
            "medium": "中等", 
            "hard": "困难"
        }
        
        for diff, name in difficulties.items():
            best = self.stats["best_scores"][diff]
            if best:
                print(f"  {name}: {best}次")
            else:
                print(f"  {name}: 暂无记录")
    
    def reset_statistics(self):
        """重置统计数据"""
        confirm = input("确定要重置所有统计数据吗？(yes/no): ").lower()
        if confirm in ['yes', 'y', '是']:
            self.stats = {
                "games_played": 0,
                "games_won": 0,
                "best_scores": {
                    "easy": None,
                    "medium": None,
                    "hard": None
                },
                "total_time": 0
            }
            self.save_stats()
            print("✅ 统计数据已重置")
        else:
            print("❌ 取消重置")
    
    def main_menu(self):
        """主菜单"""
        print("🎯 猜数字游戏")
        print("=" * 40)
        print("欢迎来到猜数字游戏！")
        
        while True:
            print("\n" + "=" * 30)
            print("请选择:")
            print("1. 🎮 开始游戏")
            print("2. 📊 查看统计")
            print("3. 🔄 重置统计")
            print("4. ❓ 游戏帮助")
            print("5. 👋 退出游戏")
            
            try:
                choice = int(input("请输入选择 (1-5): "))
                
                if choice == 1:
                    settings = self.get_difficulty_settings()
                    if settings[0] is not None:
                        max_num, max_attempts, difficulty, difficulty_name = settings
                        
                        # 开始游戏循环
                        while True:
                            won = self.play_single_game(max_num, max_attempts, difficulty, difficulty_name)
                            
                            # 询问是否继续
                            while True:
                                continue_game = input("\n是否继续游戏？(y/n): ").lower()
                                if continue_game in ['y', 'yes', '是']:
                                    break
                                elif continue_game in ['n', 'no', '否']:
                                    break
                                else:
                                    print("请输入 y 或 n")
                            
                            if continue_game in ['n', 'no', '否']:
                                break
                        
                        # 保存统计数据
                        self.save_stats()
                
                elif choice == 2:
                    self.show_statistics()
                
                elif choice == 3:
                    self.reset_statistics()
                
                elif choice == 4:
                    self.show_help()
                
                elif choice == 5:
                    print("谢谢游戏！再见！👋")
                    self.save_stats()
                    break
                
                else:
                    print("❌ 无效选择，请重试")
            
            except ValueError:
                print("❌ 请输入有效的数字")
            except KeyboardInterrupt:
                print("\n游戏被中断，再见！")
                self.save_stats()
                break
    
    def show_help(self):
        """显示帮助信息"""
        print("\n❓ 游戏帮助")
        print("=" * 40)
        print("🎯 游戏目标：")
        print("  在有限的次数内猜出电脑想的数字")
        print()
        print("🎮 游戏规则：")
        print("  1. 选择难度（简单/中等/困难/自定义）")
        print("  2. 电脑会在指定范围内随机选择一个数字")
        print("  3. 你需要在规定次数内猜出这个数字")
        print("  4. 每次猜测后会得到提示（太大/太小）")
        print()
        print("💡 特殊命令：")
        print("  - 输入 'hint' 获取一次提示（影响得分）")
        print("  - 输入 'quit' 退出当前游戏")
        print()
        print("🏆 得分系统：")
        print("  - 基础分：1000分")
        print("  - 每多一次尝试：-100分")
        print("  - 用时过长：-1分/秒（最多-300分）")
        print("  - 使用提示：-200分")
        print()
        print("📊 统计功能：")
        print("  - 记录游戏次数和胜率")
        print("  - 保存各难度最佳成绩")
        print("  - 计算平均用时")

def main():
    """主程序入口"""
    game = GuessNumberGame()
    game.main_menu()

if __name__ == "__main__":
    main()