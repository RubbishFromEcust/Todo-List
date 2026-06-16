"""
数据持久化服务
"""

import json
import os
from typing import List
from ..models.project import Project
from ..utils.constants import DATA_FILE


class StorageService:
    """负责数据的加载与保存"""

    def __init__(self, file_path: str = DATA_FILE):
        self.file_path = file_path

    def load_projects(self) -> List[Project]:
        """从 JSON 文件加载项目列表"""
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return [Project.from_dict(p_data) for p_data in data.get('projects', [])]
        except (json.JSONDecodeError, KeyError, IOError) as e:
            print(f"加载数据失败: {e}，将初始化空列表")
            return []

    def save_projects(self, projects: List[Project]) -> bool:
        """将项目列表保存到 JSON 文件"""
        try:
            # 确保数据目录存在
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

            data = {
                'projects': [p.to_dict() for p in projects]
            }
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            print(f"保存数据失败: {e}")
            return False