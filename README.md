# Python后端学习计划

一个结构化的、循序渐进的Python后端开发学习系统，帮助学习者从零基础逐步掌握Python后端开发的核心技能。该项目包含完整的学习计划、实践项目和代码示例，采用"边学边练"的教学理念。

## ✨ 功能特性

- **🎯 结构化学习路径**: 10个学习模块，从Python基础到后端开发
- **📚 丰富的学习资源**: 每个模块包含理论说明、代码示例和练习项目
- **📊 进度跟踪**: 自动记录学习进度，支持数据持久化
- **💻 可运行代码示例**: 每个模块至少3个可运行的代码示例
- **🛠️ 实践项目**: 每个模块配有对应的练习项目和参考实现
- **🔗 依赖管理**: 智能的前置依赖验证，确保学习顺序
- **🖥️ CLI界面**: 友好的命令行交互界面
- **🧪 测试驱动**: 包含单元测试和基于属性的测试

## 🎯 学习路径

本学习计划包含10个核心模块，总计约40小时：

### 基础阶段 (15小时)
1. **Python基础语法** (3小时) - 无前置要求
   - 变量、数据类型、运算符、输入输出

2. **数据结构基础** (3小时) - 需要完成模块1
   - 列表、字典、数据结构选择

3. **程序控制流** (3小时) - 需要完成模块1
   - 条件语句、循环结构、循环控制

4. **函数编程** (3小时) - 需要完成模块1-3
   - 函数定义、参数、返回值、作用域

5. **面向对象编程** (3小时) - 需要完成模块1-4
   - 类和对象、继承、特殊方法、封装

### 进阶阶段 (8小时)
6. **项目架构设计** (4小时) - 需要完成模块1-5
   - 项目结构、类协作、枚举、日期时间

7. **数据持久化和文件处理** (4小时) - 需要完成模块6
   - JSON处理、文件I/O、CSV处理、备份机制

### 后端开发阶段 (17小时)
8. **Web框架基础** (6小时) - 需要完成模块1-7
   - FastAPI框架、路由、请求处理、响应格式化

9. **数据库操作** (6小时) - 需要完成模块1-7
   - SQLite、PostgreSQL、SQLAlchemy ORM、数据库设计

10. **API设计和认证** (8小时) - 需要完成模块8-9
    - RESTful API、JWT认证、权限控制、安全最佳实践

## 🚀 快速开始

### 1. 环境准备

确保你的系统已安装Python 3.8或更高版本：

```bash
python --version  # 应该显示 Python 3.8+
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 开始学习

#### 方式一：使用交互式学习工具（推荐）

```bash
python start_learning.py
```

这个工具提供了友好的菜单界面，你可以：
- 📚 查看所有学习模块
- 📖 查看模块详细内容
- 📊 跟踪学习进度
- ✅ 标记模块完成
- 💡 获取学习建议

#### 方式二：使用CLI命令行界面

```bash
# 查看所有学习模块
python -m src.cli list

# 查看特定模块详情
python -m src.cli show module-01-python-basics

# 查看学习进度
python -m src.cli progress

# 运行代码示例
python -m src.cli run-example module-01-python-basics example-01

# 创建练习项目脚手架
python -m src.cli create-project module-01-python-basics project-01
```

### 4. 查看演示

运行演示脚本了解系统功能：

```bash
python demo.py
```

## 📖 使用方法

### 编程方式使用

#### 学习计划管理

```python
from src.learning_plan_manager import LearningPlanManager

# 初始化学习计划管理器
manager = LearningPlanManager("data/learning_plan.json")
manager.load_modules()

# 查看所有模块
modules = manager.get_all_modules()
for module in modules:
    print(f"{module.order}. {module.title} - {module.estimated_hours}小时")

# 获取特定模块
module = manager.get_module("module-01-python-basics")
print(f"模块: {module.title}")
print(f"学习目标: {', '.join(module.learning_objectives)}")

# 检查前置依赖
completed = {"module-01-python-basics"}
can_access, message = manager.can_access_module("module-02-data-structures", completed)
if can_access:
    print("可以开始学习！")
else:
    print(f"需要先完成: {message}")
```

#### 进度跟踪

```python
from src.progress_tracker import ProgressTracker

# 初始化进度跟踪器
tracker = ProgressTracker("data/my_progress.json")
tracker.load_progress()

# 标记模块完成
tracker.mark_module_complete("module-01-python-basics")

# 标记项目完成
tracker.mark_project_complete("module-01-python-basics", "project-01-bmi-calculator")

# 查看整体进度
progress = tracker.get_overall_progress()
print(f"学习进度: {progress:.1f}%")

# 获取已完成的模块
completed_modules = tracker.get_completed_modules()
print(f"已完成模块: {completed_modules}")

# 保存进度
tracker.save_progress()
```

#### 代码示例管理

```python
from src.code_example_manager import CodeExampleManager

# 初始化代码示例管理器
example_manager = CodeExampleManager("learning_materials")

# 获取模块的所有代码示例
examples = example_manager.list_examples("module-01-python-basics")
for example in examples:
    print(f"示例: {example.title} - {example.description}")

# 运行代码示例
example = example_manager.get_example("module-01-python-basics", "example-01")
result = example_manager.run_example(example)
if result.success:
    print("执行成功:")
    print(result.output)
else:
    print("执行失败:")
    print(result.error)
```

#### 练习项目管理

```python
from src.practice_project_manager import PracticeProjectManager

# 初始化练习项目管理器
project_manager = PracticeProjectManager("examples")

# 获取练习项目
project = project_manager.get_project("module-01", "todo_manager")
print(f"项目: {project.title}")
print(f"难度: {project.difficulty}")
print(f"要求: {', '.join(project.requirements)}")

# 创建项目脚手架
project_manager.create_project_scaffold(project, "./my_projects/todo_manager")

# 获取参考实现
solution = project_manager.get_reference_solution("module-01", "todo_manager")
print("参考实现:")
print(solution)
```

## 📁 项目结构

```
.
├── data/                          # 数据文件
│   ├── learning_plan.json        # 学习计划数据
│   ├── learning_plan_complete.json # 完整学习计划数据
│   └── demo_progress.json        # 演示进度数据
├── src/                          # 源代码
│   ├── models/                   # 数据模型
│   │   ├── core.py              # 核心数据模型
│   │   ├── progress.py          # 进度相关模型
│   │   ├── results.py           # 结果相关模型
│   │   └── exceptions.py        # 自定义异常
│   ├── cli/                     # CLI命令行界面
│   ├── learning_plan_manager.py  # 学习计划管理器
│   ├── progress_tracker.py       # 进度跟踪器
│   ├── code_example_manager.py   # 代码示例管理器
│   ├── practice_project_manager.py # 练习项目管理器
│   └── exceptions.py             # 全局异常定义
├── learning_materials/           # 现有学习材料
│   ├── day01_basics/            # 第1天：Python基础
│   ├── day02_lists_dicts/       # 第2天：列表和字典
│   ├── day03_control_flow/      # 第3天：控制流
│   ├── day04_functions/         # 第4天：函数
│   ├── day05_oop/              # 第5天：面向对象编程
│   ├── day06_comprehensive_project/ # 第6天：综合项目（上）
│   ├── day07_comprehensive_project/ # 第7天：综合项目（下）
│   └── PROGRESS.md             # 学习进度跟踪
├── examples/                    # 练习项目示例
│   └── module-01/              # 模块1的练习项目
├── tests/                       # 测试文件
│   ├── unit/                   # 单元测试
│   ├── property/               # 基于属性的测试
│   └── integration/            # 集成测试
├── start_learning.py           # 交互式学习工具
├── demo.py                     # 演示脚本
├── quick_start.py             # 快速开始脚本
├── requirements.txt           # 项目依赖
├── pytest.ini               # pytest配置
├── QUICKSTART.md            # 快速入门指南
├── LEARNING_ROADMAP.md      # 学习路线图
└── README.md               # 本文件
```

## 📚 现有学习材料说明

本项目包含完整的7天Python基础学习内容，位于 `learning_materials/` 目录：

### 学习材料结构

- **day01_basics/**: Python基础语法、变量、数据类型
- **day02_lists_dicts/**: 列表和字典操作
- **day03_control_flow/**: 条件语句和循环结构
- **day04_functions/**: 函数定义和使用
- **day05_oop/**: 面向对象编程基础
- **day06_comprehensive_project/**: 综合项目开发（上）
- **day07_comprehensive_project/**: 综合项目开发（下）

### 每天内容包含

- **lesson.md**: 详细的教程文档
- **example*.py**: 3个可运行的代码示例
- **project_*.py**: 对应的练习项目

### 如何使用现有材料

1. **按顺序学习**: 从day01开始，逐步进行
2. **阅读教程**: 先阅读lesson.md了解理论知识
3. **运行示例**: 执行example*.py文件查看代码效果
4. **完成项目**: 独立完成project_*.py项目
5. **跟踪进度**: 在PROGRESS.md中记录学习进度

### 与新系统的集成

现有学习材料已完全集成到新的学习计划系统中：
- 自动加载现有的代码示例和项目
- 支持通过CLI运行现有示例
- 进度跟踪包含现有内容的完成状态
- 保持原有的学习路径和难度递进

## 💡 学习建议

1. **按顺序学习** - 每个模块都有前置依赖，建议按照顺序学习
2. **动手实践** - 每个模块都有练习项目，务必完成
3. **运行代码示例** - 每个模块至少包含3个可运行的代码示例
4. **完成练习项目** - 每个模块都有对应的练习项目和参考实现
5. **记录笔记** - 记录学习过程中的重点和疑问
6. **定期复习** - 定期回顾已学内容，巩固知识
7. **查阅文档** - 遇到问题及时查阅官方文档
8. **利用现有材料** - 充分利用learning_materials目录中的7天学习内容

## 🎓 学习模块详情

### 基础阶段 (模块1-5)

#### 模块1: Python基础语法
**学习目标:**
- 掌握Python基本语法和数据类型
- 理解变量命名规则和数据操作
- 学会使用input()函数进行用户交互
- 掌握字符串格式化和基本运算

**代码示例:** 个人信息展示、简单计算器、用户输入处理
**练习项目:** BMI计算器
**对应材料:** learning_materials/day01_basics/

#### 模块2: 数据结构基础
**学习目标:**
- 掌握列表的创建、访问和操作
- 理解字典的键值对存储机制
- 学会选择合适的数据结构
- 掌握列表推导式等高级特性

**代码示例:** 购物清单管理、学生信息管理、班级成绩统计
**练习项目:** 待办事项管理器
**对应材料:** learning_materials/day02_lists_dicts/

#### 模块3: 程序控制流
**学习目标:**
- 掌握if/else条件语句
- 理解for和while循环的使用场景
- 学会使用break和continue控制循环
- 掌握嵌套循环的编写

**代码示例:** 成绩等级判断、数字模式、简单游戏
**练习项目:** 猜数字游戏
**对应材料:** learning_materials/day03_control_flow/

#### 模块4: 函数编程
**学习目标:**
- 理解函数的概念和作用
- 掌握函数参数的各种类型
- 理解返回值和作用域
- 学会编写函数文档

**代码示例:** 数学计算函数库、字符串处理函数、数据处理函数
**练习项目:** 多功能计算器
**对应材料:** learning_materials/day04_functions/

#### 模块5: 面向对象编程
**学习目标:**
- 理解类和对象的概念
- 掌握属性和方法的定义
- 理解继承和多态
- 学会使用特殊方法

**代码示例:** 基础类定义、继承示例、特殊方法
**练习项目:** 银行账户系统
**对应材料:** learning_materials/day05_oop/

### 进阶阶段 (模块6-7)

#### 模块6: 项目架构设计
**学习目标:**
- 学习项目结构设计
- 理解类之间的协作关系
- 掌握枚举和日期时间处理
- 学会项目组织最佳实践

**练习项目:** 任务管理系统（第一部分）
**对应材料:** learning_materials/day06_comprehensive_project/

#### 模块7: 数据持久化和文件处理
**学习目标:**
- 掌握JSON文件读写
- 理解文件路径处理
- 学会CSV文件操作
- 掌握异常处理和错误管理

**练习项目:** 完整的任务管理系统
**对应材料:** learning_materials/day07_comprehensive_project/

### 后端开发阶段 (模块8-10)

#### 模块8: Web框架基础
**学习目标:**
- 掌握FastAPI框架的基本使用
- 理解路由定义和请求处理
- 学会处理不同类型的HTTP请求
- 掌握响应格式化和状态码

**代码示例:** 基础路由、请求处理、API设计
**练习项目:** RESTful API服务

#### 模块9: 数据库操作
**学习目标:**
- 理解关系型数据库的基本概念
- 掌握SQLite和PostgreSQL的使用
- 学会使用SQLAlchemy ORM
- 理解数据库设计最佳实践

**代码示例:** 数据库连接、CRUD操作、ORM使用
**练习项目:** 数据库驱动的应用

#### 模块10: API设计和认证
**学习目标:**
- 理解RESTful API设计原则
- 掌握JWT令牌认证机制
- 学会实现基于角色的访问控制
- 掌握API安全最佳实践

**代码示例:** API设计、JWT认证、权限控制
**练习项目:** 完整的认证API系统

## 🧪 运行测试

本项目采用双重测试策略：单元测试和基于属性的测试。

### 运行所有测试

```bash
# 运行完整测试套件
pytest

# 运行测试并显示覆盖率
pytest --cov=src --cov-report=html --cov-report=term
```

### 运行特定类型的测试

```bash
# 运行单元测试
pytest tests/unit/

# 运行基于属性的测试
pytest tests/property/

# 运行集成测试
pytest tests/integration/

# 运行特定测试文件
pytest tests/test_learning_plan_manager.py
```

### 测试覆盖率

查看详细的测试覆盖率报告：

```bash
# 生成HTML覆盖率报告
pytest --cov=src --cov-report=html

# 在浏览器中查看报告
open htmlcov/index.html  # macOS
# 或
xdg-open htmlcov/index.html  # Linux
```

### 基于属性的测试

本项目使用Hypothesis库进行基于属性的测试，验证14个核心正确性属性：

- **属性1-4**: 学习计划管理相关属性
- **属性5-6**: 练习项目管理相关属性  
- **属性7-9**: 代码示例管理相关属性
- **属性10-14**: 进度跟踪相关属性

运行属性测试时会自动生成大量随机测试数据，确保系统在各种输入下的正确性。

## 📚 更多资源

- [QUICKSTART.md](QUICKSTART.md) - 详细的快速入门指南
- [LEARNING_ROADMAP.md](LEARNING_ROADMAP.md) - 学习路线图与建议
- [learning_materials/](learning_materials/) - 完整的7天Python基础学习内容
- [Python官方文档](https://docs.python.org/zh-cn/3/)
- [FastAPI文档](https://fastapi.tiangolo.com/zh/)
- [SQLAlchemy文档](https://docs.sqlalchemy.org/)
- [pytest文档](https://docs.pytest.org/)
- [Hypothesis文档](https://hypothesis.readthedocs.io/)

## 🏗️ 技术架构

### 核心组件

- **学习计划管理器**: 管理学习模块的加载、排序和展示
- **进度跟踪器**: 记录和管理学习进度，支持数据持久化
- **代码示例管理器**: 管理和执行代码示例
- **练习项目管理器**: 管理练习项目的创建和验证

### 数据存储

- **学习计划数据**: JSON格式存储模块元数据
- **进度数据**: JSON格式存储学习进度
- **代码示例**: Python文件形式存储在learning_materials目录

### 测试策略

- **单元测试**: 验证特定功能和边缘情况
- **基于属性的测试**: 验证系统的通用正确性属性
- **集成测试**: 验证组件间的协作

## 🤝 贡献

欢迎贡献代码示例、练习项目或改进建议！

### 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 开发环境设置

```bash
# 克隆仓库
git clone <repository-url>
cd python-backend-learning-plan

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或
venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -r requirements.txt

# 运行测试确保环境正常
pytest
```

## 📄 许可证

MIT License

---

**开始你的Python后端学习之旅吧！** 🚀

运行 `python start_learning.py` 开始学习！
