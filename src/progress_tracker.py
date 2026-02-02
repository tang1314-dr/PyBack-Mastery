"""进度跟踪器"""

import json
import os
import shutil
from datetime import datetime
from typing import Dict, Set, Optional
from pathlib import Path

from src.models import ModuleProgress, LearningProgress
from src.exceptions import LearningPlanError


class ProgressTracker:
    """进度跟踪器 - 负责记录和管理学习者的学习进度"""
    
    def __init__(self, storage_path: str, learner_id: str = "default"):
        """
        初始化进度跟踪器
        
        Args:
            storage_path: 进度数据存储文件路径
            learner_id: 学习者ID，默认为"default"
        """
        self.storage_path = storage_path
        self.learner_id = learner_id
        self.progress_data: Dict[str, ModuleProgress] = {}
    
    def mark_module_complete(self, module_id: str) -> None:
        """
        标记模块为已完成
        
        Args:
            module_id: 模块ID
        """
        if module_id not in self.progress_data:
            # 如果模块进度不存在，创建新的进度记录
            self.progress_data[module_id] = ModuleProgress(
                module_id=module_id,
                status="completed",
                completed_projects=set(),
                started_at=datetime.now(),
                completed_at=datetime.now()
            )
        else:
            # 更新现有进度
            progress = self.progress_data[module_id]
            progress.status = "completed"
            progress.completed_at = datetime.now()
            if progress.started_at is None:
                progress.started_at = datetime.now()
    
    def mark_project_complete(self, module_id: str, project_id: str) -> None:
        """
        标记练习项目为已完成
        
        Args:
            module_id: 模块ID
            project_id: 项目ID
        """
        if module_id not in self.progress_data:
            # 如果模块进度不存在，创建新的进度记录
            self.progress_data[module_id] = ModuleProgress(
                module_id=module_id,
                status="in_progress",
                completed_projects={project_id},
                started_at=datetime.now()
            )
        else:
            # 更新现有进度
            progress = self.progress_data[module_id]
            progress.completed_projects.add(project_id)
            if progress.status == "not_started":
                progress.status = "in_progress"
            if progress.started_at is None:
                progress.started_at = datetime.now()
    
    def get_module_progress(self, module_id: str) -> ModuleProgress:
        """
        获取指定模块的进度
        
        Args:
            module_id: 模块ID
            
        Returns:
            ModuleProgress: 模块进度对象，如果不存在则返回未开始状态
        """
        if module_id not in self.progress_data:
            # 返回默认的未开始状态
            return ModuleProgress(
                module_id=module_id,
                status="not_started",
                completed_projects=set()
            )
        return self.progress_data[module_id]
    
    def get_completed_modules(self) -> Set[str]:
        """
        获取已完成的模块ID集合
        
        Returns:
            Set[str]: 已完成的模块ID集合
        """
        completed = set()
        for module_id, progress in self.progress_data.items():
            if progress.status == "completed":
                completed.add(module_id)
        return completed
    
    def get_overall_progress(self, total_modules: int) -> float:
        """
        获取整体学习进度百分比
        
        Args:
            total_modules: 总模块数量
            
        Returns:
            float: 整体进度百分比 (0.0 到 100.0)
        """
        if total_modules == 0:
            return 0.0
        
        completed_count = len(self.get_completed_modules())
        return (completed_count / total_modules) * 100.0
    
    def save_progress(self) -> None:
        """
        保存进度数据到本地文件
        
        Raises:
            LearningPlanError: 当无法保存进度数据时
        """
        import logging
        logger = logging.getLogger(__name__)
        
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            
            # 序列化进度数据
            progress_dict = self._serialize_progress()
            
            # 写入文件
            with open(self.storage_path, 'w', encoding='utf-8') as f:
                json.dump(progress_dict, f, indent=2, ensure_ascii=False)
            
            logger.info(f"成功保存进度数据到: {self.storage_path}")
            
        except PermissionError:
            logger.error(f"没有权限写入进度文件: {self.storage_path}")
            raise LearningPlanError(
                f"无法保存学习进度，请检查文件权限: {self.storage_path}"
            )
        except OSError as e:
            logger.error(f"保存进度数据时发生错误: {e}")
            raise LearningPlanError(f"保存进度失败: {str(e)}")
    
    def load_progress(self) -> None:
        """
        从本地文件加载进度数据
        
        如果文件不存在或损坏，将创建备份并初始化新的进度数据
        """
        import logging
        logger = logging.getLogger(__name__)
        
        try:
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # 解析进度数据
            self.progress_data = self._parse_progress_data(data)
            logger.info(f"成功加载进度数据，共 {len(self.progress_data)} 个模块")
            
        except FileNotFoundError:
            logger.info(f"进度数据文件不存在，将创建新的进度数据: {self.storage_path}")
            self.progress_data = {}
            
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            logger.warning(f"进度数据加载失败: {e}，将创建新的进度数据")
            
            # 如果文件存在但损坏，创建备份
            if os.path.exists(self.storage_path):
                backup_path = f"{self.storage_path}.backup"
                try:
                    shutil.copy(self.storage_path, backup_path)
                    logger.info(f"已备份损坏的进度数据到: {backup_path}")
                except Exception as backup_error:
                    logger.warning(f"无法创建备份文件: {backup_error}")
            
            # 初始化新的进度数据
            self.progress_data = {}
    
    def _serialize_progress(self) -> dict:
        """
        序列化进度数据为字典格式
        
        Returns:
            dict: 可以JSON序列化的进度数据字典
        """
        modules_dict = {}
        for module_id, progress in self.progress_data.items():
            modules_dict[module_id] = {
                "module_id": progress.module_id,
                "status": progress.status,
                "completed_projects": list(progress.completed_projects),
                "started_at": progress.started_at.isoformat() if progress.started_at else None,
                "completed_at": progress.completed_at.isoformat() if progress.completed_at else None
            }
        
        return {
            "learner_id": self.learner_id,
            "modules": modules_dict,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
    
    def _parse_progress_data(self, data: dict) -> Dict[str, ModuleProgress]:
        """
        解析进度数据字典为ModuleProgress对象
        
        Args:
            data: 从JSON文件加载的进度数据字典
            
        Returns:
            Dict[str, ModuleProgress]: 模块ID到ModuleProgress对象的映射
            
        Raises:
            KeyError, TypeError, ValueError: 当数据格式不正确时
        """
        progress_dict = {}
        modules_data = data.get("modules", {})
        
        for module_id, module_data in modules_data.items():
            # 解析日期时间
            started_at = None
            if module_data.get("started_at"):
                started_at = datetime.fromisoformat(module_data["started_at"])
            
            completed_at = None
            if module_data.get("completed_at"):
                completed_at = datetime.fromisoformat(module_data["completed_at"])
            
            # 创建ModuleProgress对象
            progress = ModuleProgress(
                module_id=module_data["module_id"],
                status=module_data["status"],
                completed_projects=set(module_data.get("completed_projects", [])),
                started_at=started_at,
                completed_at=completed_at
            )
            progress_dict[module_id] = progress
        
        return progress_dict
