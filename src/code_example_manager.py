"""代码示例管理器"""

import subprocess
import time
import logging
from pathlib import Path
from typing import List, Optional

from src.models import CodeExample, ExecutionResult
from src.exceptions import LearningPlanError

# 配置日志
logger = logging.getLogger(__name__)


class CodeExampleManager:
    """代码示例管理器
    
    负责管理和展示代码示例，提供代码示例的加载、运行和验证功能。
    """
    
    def __init__(self, examples_path: str):
        """初始化代码示例管理器
        
        Args:
            examples_path: 代码示例文件的根目录路径
        """
        self.examples_path = examples_path
        self.examples_root = Path(examples_path)
        
        # 确保示例目录存在
        if not self.examples_root.exists():
            logger.warning(f"代码示例目录不存在: {examples_path}")
    
    def get_example(self, module_id: str, example_id: str) -> Optional[CodeExample]:
        """获取指定的代码示例
        
        Args:
            module_id: 模块ID
            example_id: 示例ID
            
        Returns:
            CodeExample对象，如果不存在则返回None
            
        Note:
            此方法需要配合LearningPlanManager使用，从模块中获取示例信息
        """
        # 这个方法通常需要从LearningPlanManager获取模块信息
        # 这里提供一个基础实现，实际使用时应该与LearningPlanManager集成
        logger.warning(
            f"get_example方法需要与LearningPlanManager集成使用: "
            f"module_id={module_id}, example_id={example_id}"
        )
        return None
    
    def list_examples(self, module_id: str) -> List[CodeExample]:
        """列出模块的所有代码示例
        
        Args:
            module_id: 模块ID
            
        Returns:
            代码示例列表
            
        Note:
            此方法需要配合LearningPlanManager使用，从模块中获取示例列表
        """
        # 这个方法通常需要从LearningPlanManager获取模块信息
        # 这里提供一个基础实现，实际使用时应该与LearningPlanManager集成
        logger.warning(
            f"list_examples方法需要与LearningPlanManager集成使用: "
            f"module_id={module_id}"
        )
        return []
    
    def run_example(self, example: CodeExample) -> ExecutionResult:
        """运行代码示例
        
        Args:
            example: 要运行的代码示例
            
        Returns:
            ExecutionResult对象，包含执行结果
            
        Raises:
            LearningPlanError: 当示例文件不存在时
        """
        # 构建完整的文件路径 - 相对于当前工作目录
        if Path(example.file_path).is_absolute():
            file_path = Path(example.file_path)
        else:
            # 相对路径，相对于当前工作目录
            file_path = Path(example.file_path)
        
        # 检查文件是否存在
        if not file_path.exists():
            logger.error(f"代码示例文件不存在: {file_path.absolute()}")
            raise LearningPlanError(f"代码示例文件不存在: {example.file_path}")
        
        start_time = time.time()
        
        try:
            # 执行代码示例
            logger.info(f"开始执行代码示例: {example.title} ({file_path})")
            
            result = subprocess.run(
                ['python', str(file_path)],
                capture_output=True,
                text=True,
                timeout=30  # 30秒超时
            )
            
            execution_time = time.time() - start_time
            
            if result.returncode == 0:
                logger.info(f"代码示例执行成功: {example.title}")
                return ExecutionResult(
                    success=True,
                    output=result.stdout,
                    error=None,
                    execution_time=execution_time
                )
            else:
                logger.warning(
                    f"代码示例执行失败: {example.title}, "
                    f"返回码: {result.returncode}"
                )
                return ExecutionResult(
                    success=False,
                    output=result.stdout,
                    error=result.stderr,
                    execution_time=execution_time
                )
        
        except subprocess.TimeoutExpired:
            execution_time = time.time() - start_time
            logger.error(f"代码示例执行超时: {example.title}")
            return ExecutionResult(
                success=False,
                output="",
                error="代码执行超时（超过30秒）",
                execution_time=execution_time
            )
        
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(f"执行代码示例时发生错误: {example.title}, 错误: {str(e)}")
            return ExecutionResult(
                success=False,
                output="",
                error=f"执行错误: {str(e)}",
                execution_time=execution_time
            )
    
    def validate_example(self, example: CodeExample) -> bool:
        """验证代码示例是否可以正常运行
        
        Args:
            example: 要验证的代码示例
            
        Returns:
            如果代码示例可以正常运行返回True，否则返回False
        """
        try:
            result = self.run_example(example)
            
            if result.success:
                logger.info(f"代码示例验证通过: {example.title}")
                return True
            else:
                logger.warning(
                    f"代码示例验证失败: {example.title}, "
                    f"错误: {result.error}"
                )
                return False
        
        except LearningPlanError as e:
            logger.error(f"验证代码示例时出错: {example.title}, 错误: {str(e)}")
            return False
        
        except Exception as e:
            logger.error(
                f"验证代码示例时发生未预期的错误: {example.title}, "
                f"错误: {str(e)}"
            )
            return False
