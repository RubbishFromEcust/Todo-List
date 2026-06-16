"""
项目管理服务
"""

from typing import List, Optional
from ..models.project import Project
from .storage import StorageService


class ProjectManager:
    """管理所有项目的业务逻辑"""

    def __init__(self, storage: StorageService = None):
        self.storage = storage or StorageService()
        self.projects: List[Project] = []
        self._current_project: Optional[Project] = None

    @property
    def current_project(self) -> Optional[Project]:
        return self._current_project

    def load(self) -> None:
        """加载数据"""
        self.projects = self.storage.load_projects()
        if self.projects:
            self._current_project = self.projects[0]

    def save(self) -> bool:
        """保存数据"""
        return self.storage.save_projects(self.projects)

    def create_project(self, name: str) -> Optional[Project]:
        """创建新项目，重名返回 None"""
        if any(p.name == name for p in self.projects):
            return None
        project = Project(name)
        self.projects.append(project)
        self.save()
        return project

    def delete_project(self, project: Project) -> None:
        """删除项目"""
        if project in self.projects:
            self.projects.remove(project)
            self._current_project = self.projects[0] if self.projects else None
            self.save()

    def select_project(self, name: str) -> Optional[Project]:
        """按名称选中项目"""
        for p in self.projects:
            if p.name == name:
                self._current_project = p
                return p
        return None

    def get_project_names(self) -> List[str]:
        """获取所有项目名称列表"""
        return [p.name for p in self.projects]

    def add_item(self, text: str) -> None:
        """向当前项目添加事项"""
        if self._current_project:
            self._current_project.add_item(text)
            self.save()

    def toggle_item(self, index: int) -> None:
        """切换当前项目中事项的完成状态"""
        if self._current_project and 0 <= index < len(self._current_project.items):
            self._current_project.items[index].toggle()
            self.save()

    def delete_item(self, index: int) -> None:
        """删除当前项目中的事项"""
        if self._current_project:
            self._current_project.remove_item(index)
            self.save()