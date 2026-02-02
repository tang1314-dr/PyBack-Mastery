"""练习项目管理器"""

import subprocess
import shutil
import logging
from pathlib import Path
from typing import Optional

from src.models import PracticeProject, ValidationResult
from src.exceptions import LearningPlanError

# 配置日志
logger = logging.getLogger(__name__)


class PracticeProjectManager:
    """练习项目管理器
    
    负责管理练习项目的创建和验证，提供项目脚手架创建、参考实现获取和项目验证功能。
    """
    
    def __init__(self, projects_path: str, learning_plan_manager=None):
        """初始化练习项目管理器
        
        Args:
            projects_path: 练习项目文件的根目录路径
            learning_plan_manager: 学习计划管理器实例，用于获取项目信息
        """
        self.projects_path = projects_path
        self.projects_root = Path(projects_path)
        self.learning_plan_manager = learning_plan_manager
        
        # 确保项目目录存在
        if not self.projects_root.exists():
            logger.warning(f"练习项目目录不存在: {projects_path}")
    
    def get_project(self, module_id: str, project_id: str) -> Optional[PracticeProject]:
        """获取指定的练习项目
        
        Args:
            module_id: 模块ID
            project_id: 项目ID
            
        Returns:
            PracticeProject对象，如果不存在则返回None
        """
        if not self.learning_plan_manager:
            logger.error("PracticeProjectManager需要LearningPlanManager实例才能获取项目信息")
            return None
        
        # 从学习计划管理器获取模块
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            logger.warning(f"模块不存在: {module_id}")
            return None
        
        # 在模块的练习项目中查找指定项目
        for project in module.practice_projects:
            if project.id == project_id:
                logger.info(f"找到练习项目: {project.title} (模块: {module.title})")
                return project
        
        logger.warning(f"在模块 {module_id} 中未找到项目 {project_id}")
        return None
    
    def create_project_scaffold(
        self, 
        project: PracticeProject, 
        target_path: str
    ) -> None:
        """创建练习项目的初始代码框架
        
        Args:
            project: 练习项目对象
            target_path: 目标路径，项目将被创建在此路径
            
        Raises:
            LearningPlanError: 当脚手架路径不存在或复制失败时
        """
        # 构建脚手架的完整路径
        scaffold_source = self.projects_root / project.scaffold_path
        target = Path(target_path)
        
        # 检查脚手架是否存在
        if not scaffold_source.exists():
            logger.error(f"项目脚手架不存在: {scaffold_source}")
            raise LearningPlanError(
                f"项目脚手架不存在: {project.scaffold_path}"
            )
        
        # 检查目标路径是否已存在
        if target.exists():
            logger.error(f"目标路径已存在: {target_path}")
            raise LearningPlanError(
                f"目标路径已存在: {target_path}，请选择其他路径或删除现有目录"
            )
        
        try:
            # 复制脚手架到目标路径
            logger.info(
                f"开始创建项目脚手架: {project.title} -> {target_path}"
            )
            
            if scaffold_source.is_file():
                # 如果是单个文件，创建目标目录并复制文件
                target.mkdir(parents=True, exist_ok=True)
                shutil.copy2(scaffold_source, target / scaffold_source.name)
            else:
                # 如果是目录，复制整个目录
                shutil.copytree(scaffold_source, target)
            
            logger.info(f"项目脚手架创建成功: {project.title}")
        
        except PermissionError as e:
            logger.error(f"没有权限创建项目脚手架: {e}")
            raise LearningPlanError(
                f"没有权限创建项目脚手架，请检查文件权限: {target_path}"
            )
        
        except OSError as e:
            logger.error(f"创建项目脚手架时发生错误: {e}")
            raise LearningPlanError(f"创建项目脚手架失败: {str(e)}")
    
    def get_reference_solution(
        self, 
        module_id: str, 
        project_id: str
    ) -> str:
        """获取练习项目的参考实现
        
        Args:
            module_id: 模块ID
            project_id: 项目ID
            
        Returns:
            参考实现的文件内容
            
        Raises:
            LearningPlanError: 当参考实现不存在时
        """
        if not self.learning_plan_manager:
            logger.error("PracticeProjectManager需要LearningPlanManager实例才能获取参考实现")
            raise LearningPlanError("PracticeProjectManager需要LearningPlanManager实例")
        
        # 获取项目信息
        project = self.get_project(module_id, project_id)
        if not project:
            raise LearningPlanError(f"项目不存在: {module_id}/{project_id}")
        
        # 构建参考实现的完整路径
        solution_path = self.projects_root / project.solution_path
        
        # 检查参考实现是否存在
        if not solution_path.exists():
            logger.error(f"参考实现不存在: {solution_path}")
            raise LearningPlanError(f"参考实现不存在: {project.solution_path}")
        
        try:
            # 读取参考实现内容
            if solution_path.is_file():
                # 单个文件
                content = solution_path.read_text(encoding='utf-8')
                logger.info(f"成功读取参考实现: {project.title}")
                return content
            else:
                # 目录 - 返回目录结构和主要文件内容
                content_parts = [f"# 参考实现: {project.title}\n"]
                content_parts.append(f"## 目录结构\n")
                
                # 列出目录结构
                for item in sorted(solution_path.rglob("*")):
                    if item.is_file():
                        relative_path = item.relative_to(solution_path)
                        content_parts.append(f"- {relative_path}")
                
                content_parts.append("\n## 文件内容\n")
                
                # 读取Python文件内容
                for py_file in sorted(solution_path.rglob("*.py")):
                    relative_path = py_file.relative_to(solution_path)
                    content_parts.append(f"### {relative_path}\n")
                    content_parts.append("```python")
                    content_parts.append(py_file.read_text(encoding='utf-8'))
                    content_parts.append("```\n")
                
                content = "\n".join(content_parts)
                logger.info(f"成功读取参考实现目录: {project.title}")
                return content
        
        except UnicodeDecodeError as e:
            logger.error(f"读取参考实现时编码错误: {e}")
            raise LearningPlanError(f"参考实现文件编码错误: {str(e)}")
        
        except OSError as e:
            logger.error(f"读取参考实现时发生错误: {e}")
            raise LearningPlanError(f"读取参考实现失败: {str(e)}")
    
    def validate_project(self, project_path: str) -> ValidationResult:
        """验证练习项目是否完成
        
        通过运行项目的测试文件来验证项目是否正确完成。
        
        Args:
            project_path: 项目路径
            
        Returns:
            ValidationResult对象，包含验证结果
            
        Raises:
            LearningPlanError: 当项目路径不存在时
        """
        project_dir = Path(project_path)
        
        # 检查项目路径是否存在
        if not project_dir.exists():
            logger.error(f"项目路径不存在: {project_path}")
            raise LearningPlanError(f"项目路径不存在: {project_path}")
        
        # 查找测试文件
        test_files = list(project_dir.glob("test_*.py")) + list(project_dir.glob("*_test.py"))
        
        if not test_files:
            logger.warning(f"项目中没有找到测试文件: {project_path}")
            return ValidationResult(
                is_valid=False,
                passed_tests=0,
                total_tests=0,
                errors=["项目中没有找到测试文件"],
                suggestions=["请确保项目包含测试文件（test_*.py 或 *_test.py）"]
            )
        
        try:
            # 运行pytest测试
            logger.info(f"开始验证项目: {project_path}")
            
            result = subprocess.run(
                ['pytest', str(project_dir), '-v', '--tb=short'],
                capture_output=True,
                text=True,
                timeout=60  # 60秒超时
            )
            
            # 解析测试结果
            output = result.stdout + result.stderr
            
            # 简单的测试结果解析
            passed_tests = 0
            failed_tests = 0
            errors = []
            
            # 查找pytest输出中的测试统计信息
            for line in output.split('\n'):
                # 尝试解析类似 "5 passed, 2 failed" 或 "5 passed" 的格式
                if 'passed' in line.lower() or 'failed' in line.lower():
                    # 移除逗号以便更容易解析
                    line_clean = line.replace(',', ' ')
                    parts = line_clean.split()
                    for i, part in enumerate(parts):
                        if part == 'passed' and i > 0:
                            try:
                                passed_tests = int(parts[i-1])
                            except ValueError:
                                pass
                        if part == 'failed' and i > 0:
                            try:
                                failed_tests = int(parts[i-1])
                            except ValueError:
                                pass
                
                # 收集错误信息
                if 'FAILED' in line or 'ERROR' in line:
                    errors.append(line.strip())
            
            # 计算总测试数
            total_tests = passed_tests + failed_tests
            
            # 判断是否验证通过
            is_valid = result.returncode == 0 and passed_tests > 0
            
            # 生成建议
            suggestions = []
            if not is_valid:
                if passed_tests == 0:
                    suggestions.append("所有测试都失败了，请检查代码实现")
                else:
                    suggestions.append(f"还有 {total_tests - passed_tests} 个测试未通过")
                suggestions.append("查看上面的错误信息，修复代码后重新验证")
            
            logger.info(
                f"项目验证完成: {project_path}, "
                f"通过: {passed_tests}/{total_tests}"
            )
            
            return ValidationResult(
                is_valid=is_valid,
                passed_tests=passed_tests,
                total_tests=total_tests,
                errors=errors[:10],  # 最多返回10个错误
                suggestions=suggestions
            )
        
        except subprocess.TimeoutExpired:
            logger.error(f"项目验证超时: {project_path}")
            return ValidationResult(
                is_valid=False,
                passed_tests=0,
                total_tests=0,
                errors=["测试执行超时（超过60秒）"],
                suggestions=["检查是否有死循环或长时间运行的代码"]
            )
        
        except FileNotFoundError:
            logger.error("pytest未安装或不在PATH中")
            return ValidationResult(
                is_valid=False,
                passed_tests=0,
                total_tests=0,
                errors=["pytest未安装或不在PATH中"],
                suggestions=["请安装pytest: pip install pytest"]
            )
        
        except Exception as e:
            logger.error(f"验证项目时发生错误: {e}")
            return ValidationResult(
                is_valid=False,
                passed_tests=0,
                total_tests=0,
                errors=[f"验证错误: {str(e)}"],
                suggestions=["请检查项目结构和测试文件是否正确"]
            )
