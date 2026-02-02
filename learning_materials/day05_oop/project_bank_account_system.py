#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
第5天项目：银行账户管理系统

项目要求：
1. 创建银行账户类，支持基本的银行操作
2. 实现不同类型的账户（储蓄账户、支票账户）
3. 实现银行类来管理多个账户
4. 使用面向对象的特性：继承、封装、多态
5. 实现特殊方法来增强类的功能
6. 添加交易历史记录和账户报告功能

学习目标：
- 综合运用面向对象编程的所有概念
- 理解类的设计和继承层次
- 掌握数据封装和访问控制
- 学会使用特殊方法增强类功能
"""

from datetime import datetime
import json

print("=== 第5天项目：银行账户管理系统 ===\n")

# 1. 基础账户类
class Account:
    """银行账户基类"""
    
    # 类属性：账户计数器
    _account_counter = 1000
    
    def __init__(self, holder_name, initial_balance=0):
        """初始化账户"""
        # 生成唯一账号
        Account._account_counter += 1
        self.account_number = str(Account._account_counter)
        
        self.holder_name = holder_name
        self.__balance = initial_balance  # 私有属性
        self.__transactions = []          # 私有属性
        self.created_date = datetime.now()
        self.is_active = True
        
        # 记录开户交易
        self.__add_transaction("开户", initial_balance, "账户创建")
        
        print(f"✅ 账户创建成功！账号：{self.account_number}，户主：{holder_name}")
    
    def __str__(self):
        """用户友好的字符串表示"""
        status = "活跃" if self.is_active else "冻结"
        return f"账户 {self.account_number} - {self.holder_name} (余额: ¥{self.__balance:.2f}, 状态: {status})"
    
    def __repr__(self):
        """开发者友好的字符串表示"""
        return f"Account('{self.holder_name}', {self.__balance})"
    
    def __eq__(self, other):
        """账户相等比较"""
        if isinstance(other, Account):
            return self.account_number == other.account_number
        return False
    
    def __lt__(self, other):
        """账户比较（按余额）"""
        if isinstance(other, Account):
            return self.__balance < other.__balance
        return NotImplemented
    
    def __len__(self):
        """返回交易记录数量"""
        return len(self.__transactions)
    
    def __bool__(self):
        """账户是否有余额且活跃"""
        return self.__balance > 0 and self.is_active
    
    def __getitem__(self, index):
        """获取交易记录"""
        return self.__transactions[index]
    
    def __add_transaction(self, transaction_type, amount, description=""):
        """私有方法：添加交易记录"""
        transaction = {
            'type': transaction_type,
            'amount': amount,
            'balance': self.__balance,
            'description': description,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.__transactions.append(transaction)
    
    def deposit(self, amount, description="存款"):
        """存款"""
        if not self.is_active:
            print("❌ 账户已冻结，无法进行操作")
            return False
        
        if amount <= 0:
            print("❌ 存款金额必须大于0")
            return False
        
        self.__balance += amount
        self.__add_transaction("存款", amount, description)
        print(f"✅ 存款成功！金额：¥{amount:.2f}，余额：¥{self.__balance:.2f}")
        return True
    
    def withdraw(self, amount, description="取款"):
        """取款 - 基础实现，子类可以重写"""
        if not self.is_active:
            print("❌ 账户已冻结，无法进行操作")
            return False
        
        if amount <= 0:
            print("❌ 取款金额必须大于0")
            return False
        
        if amount > self.__balance:
            print(f"❌ 余额不足！当前余额：¥{self.__balance:.2f}")
            return False
        
        self.__balance -= amount
        self.__add_transaction("取款", -amount, description)
        print(f"✅ 取款成功！金额：¥{amount:.2f}，余额：¥{self.__balance:.2f}")
        return True
    
    def transfer(self, target_account, amount, description="转账"):
        """转账到另一个账户"""
        if not isinstance(target_account, Account):
            print("❌ 目标账户无效")
            return False
        
        if self.withdraw(amount, f"转账给 {target_account.account_number}"):
            if target_account.deposit(amount, f"来自 {self.account_number} 的转账"):
                print(f"✅ 转账成功！向账户 {target_account.account_number} 转账 ¥{amount:.2f}")
                return True
            else:
                # 如果目标账户存款失败，回滚
                self.deposit(amount, "转账回滚")
                print("❌ 转账失败，已回滚")
        return False
    
    def get_balance(self):
        """获取余额"""
        return self.__balance
    
    def get_transactions(self, limit=None):
        """获取交易记录"""
        if limit:
            return self.__transactions[-limit:]
        return self.__transactions.copy()
    
    def freeze_account(self):
        """冻结账户"""
        self.is_active = False
        self.__add_transaction("冻结", 0, "账户被冻结")
        print(f"🔒 账户 {self.account_number} 已冻结")
    
    def unfreeze_account(self):
        """解冻账户"""
        self.is_active = True
        self.__add_transaction("解冻", 0, "账户被解冻")
        print(f"🔓 账户 {self.account_number} 已解冻")
    
    def print_statement(self, limit=10):
        """打印账户对账单"""
        print(f"\n{'='*60}")
        print(f"账户对账单 - {self.holder_name}")
        print(f"账号：{self.account_number}")
        print(f"当前余额：¥{self.__balance:.2f}")
        print(f"账户状态：{'活跃' if self.is_active else '冻结'}")
        print(f"开户日期：{self.created_date.strftime('%Y-%m-%d')}")
        print(f"{'='*60}")
        
        recent_transactions = self.get_transactions(limit)
        if recent_transactions:
            print(f"最近 {len(recent_transactions)} 笔交易：")
            print(f"{'时间':<20} {'类型':<8} {'金额':<12} {'余额':<12} {'描述'}")
            print("-" * 60)
            for trans in recent_transactions:
                amount_str = f"¥{trans['amount']:>8.2f}" if trans['amount'] >= 0 else f"-¥{abs(trans['amount']):>7.2f}"
                print(f"{trans['timestamp']:<20} {trans['type']:<8} {amount_str:<12} ¥{trans['balance']:>8.2f} {trans['description']}")
        else:
            print("暂无交易记录")
        print(f"{'='*60}\n")

# 2. 储蓄账户类
class SavingsAccount(Account):
    """储蓄账户 - 有利息，取款有限制"""
    
    def __init__(self, holder_name, initial_balance=0, interest_rate=0.02):
        super().__init__(holder_name, initial_balance)
        self.interest_rate = interest_rate  # 年利率
        self.monthly_withdrawals = 0        # 当月取款次数
        self.max_monthly_withdrawals = 6    # 每月最大取款次数
        print(f"📈 储蓄账户创建，年利率：{interest_rate*100:.1f}%")
    
    def withdraw(self, amount, description="取款"):
        """重写取款方法 - 添加次数限制"""
        if self.monthly_withdrawals >= self.max_monthly_withdrawals:
            print(f"❌ 本月取款次数已达上限（{self.max_monthly_withdrawals}次）")
            return False
        
        if super().withdraw(amount, description):
            self.monthly_withdrawals += 1
            remaining = self.max_monthly_withdrawals - self.monthly_withdrawals
            print(f"📊 本月剩余取款次数：{remaining}")
            return True
        return False
    
    def add_interest(self):
        """添加利息（月利息）"""
        if self.get_balance() > 0:
            monthly_rate = self.interest_rate / 12
            interest = self.get_balance() * monthly_rate
            self.deposit(interest, f"利息收入 ({self.interest_rate*100:.1f}% 年利率)")
            print(f"💰 利息已添加：¥{interest:.2f}")
    
    def reset_monthly_limit(self):
        """重置月度取款限制"""
        self.monthly_withdrawals = 0
        print(f"🔄 月度取款次数已重置")

# 3. 支票账户类
class CheckingAccount(Account):
    """支票账户 - 可以透支，有透支费用"""
    
    def __init__(self, holder_name, initial_balance=0, overdraft_limit=1000):
        super().__init__(holder_name, initial_balance)
        self.overdraft_limit = overdraft_limit  # 透支限额
        self.overdraft_fee = 35                 # 透支费用
        print(f"💳 支票账户创建，透支限额：¥{overdraft_limit:.2f}")
    
    def withdraw(self, amount, description="取款"):
        """重写取款方法 - 允许透支"""
        if not self.is_active:
            print("❌ 账户已冻结，无法进行操作")
            return False
        
        if amount <= 0:
            print("❌ 取款金额必须大于0")
            return False
        
        current_balance = self.get_balance()
        available_funds = current_balance + self.overdraft_limit
        
        if amount > available_funds:
            print(f"❌ 超出可用资金！可用资金：¥{available_funds:.2f}")
            return False
        
        # 执行取款
        self._Account__balance -= amount
        self._Account__add_transaction("取款", -amount, description)
        
        # 检查是否透支
        if self.get_balance() < 0:
            # 收取透支费用
            self._Account__balance -= self.overdraft_fee
            self._Account__add_transaction("透支费", -self.overdraft_fee, "透支费用")
            print(f"⚠️  透支取款！金额：¥{amount:.2f}，透支费：¥{self.overdraft_fee:.2f}")
            print(f"当前余额：¥{self.get_balance():.2f}")
        else:
            print(f"✅ 取款成功！金额：¥{amount:.2f}，余额：¥{self.get_balance():.2f}")
        
        return True
    
    def get_available_balance(self):
        """获取可用余额（包括透支额度）"""
        return self.get_balance() + self.overdraft_limit

# 4. 银行类
class Bank:
    """银行类 - 管理多个账户"""
    
    def __init__(self, name):
        self.name = name
        self.accounts = {}  # 账号 -> 账户对象
        self.total_deposits = 0
        self.total_withdrawals = 0
        print(f"🏦 {name} 银行系统启动")
    
    def create_savings_account(self, holder_name, initial_balance=0, interest_rate=0.02):
        """创建储蓄账户"""
        account = SavingsAccount(holder_name, initial_balance, interest_rate)
        self.accounts[account.account_number] = account
        self.total_deposits += initial_balance
        return account
    
    def create_checking_account(self, holder_name, initial_balance=0, overdraft_limit=1000):
        """创建支票账户"""
        account = CheckingAccount(holder_name, initial_balance, overdraft_limit)
        self.accounts[account.account_number] = account
        self.total_deposits += initial_balance
        return account
    
    def get_account(self, account_number):
        """获取账户"""
        return self.accounts.get(account_number)
    
    def list_accounts(self):
        """列出所有账户"""
        if not self.accounts:
            print("暂无账户")
            return
        
        print(f"\n{self.name} 银行账户列表：")
        print("-" * 80)
        for account in self.accounts.values():
            account_type = "储蓄" if isinstance(account, SavingsAccount) else "支票"
            print(f"{account_type}账户 | {account}")
    
    def get_total_assets(self):
        """获取银行总资产"""
        return sum(account.get_balance() for account in self.accounts.values())
    
    def monthly_maintenance(self):
        """月度维护 - 添加利息，重置限制"""
        print(f"\n🔧 {self.name} 银行月度维护...")
        for account in self.accounts.values():
            if isinstance(account, SavingsAccount):
                account.add_interest()
                account.reset_monthly_limit()
        print("✅ 月度维护完成")
    
    def generate_report(self):
        """生成银行报告"""
        print(f"\n{'='*60}")
        print(f"{self.name} 银行运营报告")
        print(f"{'='*60}")
        print(f"总账户数：{len(self.accounts)}")
        
        savings_count = sum(1 for acc in self.accounts.values() if isinstance(acc, SavingsAccount))
        checking_count = len(self.accounts) - savings_count
        
        print(f"储蓄账户：{savings_count} 个")
        print(f"支票账户：{checking_count} 个")
        print(f"银行总资产：¥{self.get_total_assets():.2f}")
        
        active_accounts = sum(1 for acc in self.accounts.values() if acc.is_active)
        print(f"活跃账户：{active_accounts} 个")
        print(f"冻结账户：{len(self.accounts) - active_accounts} 个")
        print(f"{'='*60}\n")

# 5. 演示程序
def main():
    """主程序 - 演示银行系统功能"""
    
    # 创建银行
    bank = Bank("Python学习银行")
    
    print("\n1. 创建账户演示：")
    # 创建不同类型的账户
    alice_savings = bank.create_savings_account("Alice", 5000, 0.03)
    bob_checking = bank.create_checking_account("Bob", 2000, 1500)
    charlie_savings = bank.create_savings_account("Charlie", 1000)
    
    print("\n2. 账户列表：")
    bank.list_accounts()
    
    print("\n3. 基本操作演示：")
    # 存款操作
    alice_savings.deposit(1000, "工资存款")
    bob_checking.deposit(500, "奖金存款")
    
    # 取款操作
    alice_savings.withdraw(200, "生活费")
    bob_checking.withdraw(300, "购物")
    
    print("\n4. 转账演示：")
    # 转账操作
    alice_savings.transfer(bob_checking, 500, "借款")
    
    print("\n5. 特殊功能演示：")
    # 储蓄账户利息
    alice_savings.add_interest()
    
    # 支票账户透支
    print("\n透支测试：")
    bob_checking.withdraw(4000, "大额支出")  # 会触发透支
    
    # 储蓄账户取款限制测试
    print("\n取款限制测试：")
    for i in range(8):  # 尝试取款8次，超过限制
        alice_savings.withdraw(100, f"第{i+1}次取款")
    
    print("\n6. 账户对账单：")
    alice_savings.print_statement()
    bob_checking.print_statement()
    
    print("\n7. 账户比较演示：")
    print(f"Alice余额 > Bob余额: {alice_savings > bob_checking}")
    print(f"Alice账户交易数: {len(alice_savings)}")
    print(f"Bob账户是否有余额: {bool(bob_checking)}")
    
    print("\n8. 银行管理功能：")
    # 月度维护
    bank.monthly_maintenance()
    
    # 生成报告
    bank.generate_report()
    
    print("\n9. 账户管理演示：")
    # 冻结和解冻账户
    charlie_savings.freeze_account()
    charlie_savings.deposit(100)  # 应该失败
    charlie_savings.unfreeze_account()
    charlie_savings.deposit(100)  # 应该成功
    
    print("\n10. 最终状态：")
    bank.list_accounts()

if __name__ == "__main__":
    main()

print("\n=== 项目完成 ===")
print("\n🎉 恭喜！你已经完成了银行账户管理系统项目！")
print("\n💡 项目总结：")
print("✅ 使用了类和对象的基本概念")
print("✅ 实现了继承和方法重写")
print("✅ 使用了封装和私有属性")
print("✅ 实现了多个特殊方法")
print("✅ 展示了多态的概念")
print("✅ 创建了完整的类层次结构")
print("✅ 实现了实际的业务逻辑")

print("\n🚀 扩展建议：")
print("1. 添加数据持久化（保存到文件）")
print("2. 实现更多账户类型（定期存款、信用卡等）")
print("3. 添加用户认证和安全功能")
print("4. 实现图形用户界面")
print("5. 添加更详细的交易分类和统计")

print("\n明天我们将开始综合项目，运用所有学到的知识！💪")