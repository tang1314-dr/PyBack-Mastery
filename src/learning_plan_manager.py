"""学习计划管理器"""

import json
import logging
from typing import Dict, List, Optional, Set, Tuple
from pathlib import Path

from src.models import LearningModule, Topic, CodeExample, PracticeProject
from src.exceptions import LearningPlanError

# 配置日志
logger = logging.getLogger(__name__)


class LearningPlanManager:
    """学习计划管理器
    
    负责管理所有学习模块，提供学习路径的查询和导航功能。
    """
    
    def __init__(self, data_path: str):
        """初始化学习计划管理器
        
        Args:
            data_path: 学习计划数据文件的路径
        """
        self.data_path = data_path
        self.modules: Dict[str, LearningModule] = {}
    
    def load_modules(self) -> None:
        """从数据文件加载所有学习模块
        
        Raises:
            LearningPlanError: 当数据文件不存在或格式错误时
        """
        try:
            with open(self.data_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            logger.error(f"学习计划数据文件不存在: {self.data_path}")
            raise LearningPlanError(f"学习计划数据文件未找到: {self.data_path}")
        except json.JSONDecodeError as e:
            logger.error(f"学习计划数据格式错误: {e}")
            raise LearningPlanError(f"学习计划数据格式错误: {str(e)}")
        
        # 解析模块数据
        try:
            modules_data = data.get("modules", [])
            for module_data in modules_data:
                module = self._parse_module(module_data)
                self.modules[module.id] = module
            
            logger.info(f"成功加载 {len(self.modules)} 个学习模块")
        except (KeyError, TypeError, ValueError) as e:
            logger.error(f"解析学习模块数据时出错: {e}")
            raise LearningPlanError(f"学习模块数据格式不正确: {str(e)}")
    
    def _parse_module(self, module_data: dict) -> LearningModule:
        """解析单个模块数据
        
        Args:
            module_data: 模块的JSON数据
            
        Returns:
            LearningModule对象
        """
        # 创建学习模块
        module = LearningModule(
            id=module_data["id"],
            title=module_data["title"],
            description=module_data["description"],
            order=module_data["order"],
            prerequisites=module_data.get("prerequisites", []),
            learning_objectives=module_data.get("learning_objectives", []),
            estimated_hours=module_data.get("estimated_hours", 0)
        )
        
        # 添加知识点
        for topic_data in module_data.get("topics", []):
            topic = Topic(
                id=topic_data["id"],
                title=topic_data["title"],
                content=topic_data["content"],
                order=topic_data["order"]
            )
            module.add_topic(topic)
        
        # 添加代码示例
        for example_data in module_data.get("code_examples", []):
            example = CodeExample(
                id=example_data["id"],
                title=example_data["title"],
                description=example_data["description"],
                file_path=example_data["file_path"],
                language=example_data.get("language", "python"),
                dependencies=example_data.get("dependencies", []),
                tags=example_data.get("tags", [])
            )
            module.add_code_example(example)
        
        # 添加练习项目
        for project_data in module_data.get("practice_projects", []):
            project = PracticeProject(
                id=project_data["id"],
                title=project_data["title"],
                description=project_data["description"],
                difficulty=project_data.get("difficulty", "beginner"),
                requirements=project_data.get("requirements", []),
                scaffold_path=project_data["scaffold_path"],
                solution_path=project_data["solution_path"],
                test_file_path=project_data.get("test_file_path"),
                estimated_hours=project_data.get("estimated_hours", 0),
                tags=project_data.get("tags", [])
            )
            module.add_practice_project(project)
        
        return module
    
    def get_module(self, module_id: str) -> Optional[LearningModule]:
        """获取指定的学习模块
        
        Args:
            module_id: 模块ID
            
        Returns:
            LearningModule对象，如果不存在则返回None
        """
        if module_id not in self.modules:
            logger.warning(f"请求的模块不存在: {module_id}")
            return None
        return self.modules[module_id]
    
    def get_all_modules(self) -> List[LearningModule]:
        """获取所有学习模块，按顺序排列
        
        Returns:
            按order字段升序排列的学习模块列表
        """
        return sorted(self.modules.values(), key=lambda m: m.order)
    
    def get_next_module(self, current_module_id: str) -> Optional[LearningModule]:
        """获取下一个学习模块
        
        Args:
            current_module_id: 当前模块ID
            
        Returns:
            下一个学习模块，如果没有则返回None
        """
        current_module = self.get_module(current_module_id)
        if not current_module:
            return None
        
        all_modules = self.get_all_modules()
        current_index = next(
            (i for i, m in enumerate(all_modules) if m.id == current_module_id),
            None
        )
        
        if current_index is None or current_index >= len(all_modules) - 1:
            return None
        
        return all_modules[current_index + 1]
    
    def validate_prerequisites(
        self, 
        module_id: str, 
        completed_modules: Set[str]
    ) -> bool:
        """验证是否满足前置要求
        
        Args:
            module_id: 要验证的模块ID
            completed_modules: 已完成的模块ID集合
            
        Returns:
            如果满足所有前置要求返回True，否则返回False
        """
        module = self.get_module(module_id)
        if not module:
            return False
        
        # 检查所有前置依赖是否都已完成
        for prereq in module.prerequisites:
            if prereq not in completed_modules:
                return False
        
        return True
    
    def can_access_module(
        self, 
        module_id: str, 
        completed_modules: Set[str]
    ) -> Tuple[bool, Optional[str]]:
        """检查是否可以访问指定模块
        
        Args:
            module_id: 要访问的模块ID
            completed_modules: 已完成的模块ID集合
            
        Returns:
            元组 (是否可以访问, 错误消息)
            如果可以访问返回 (True, None)
            如果不能访问返回 (False, 错误消息)
        """
        module = self.get_module(module_id)
        if not module:
            return False, "模块不存在"
        
        if not self.validate_prerequisites(module_id, completed_modules):
            missing = set(module.prerequisites) - completed_modules
            missing_titles = [self.modules[m].title for m in missing if m in self.modules]
            return False, f"需要先完成以下模块: {', '.join(missing_titles)}"
        
        return True, None
