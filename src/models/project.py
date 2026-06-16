"""
Project 数据模型
"""

from typing import List
from .todo_item import TodoItem


class Project:
    """项目容器"""

    def __init__(self, name: str):
        self.name = name
        self.items: List[TodoItem] = []

    def add_item(self, text: str) -> TodoItem:
        """添加待办事项"""
        item = TodoItem(text)
        self.items.append(item)
        return item

    def remove_item(self, index: int) -> None:
        """按索引删除待办事项"""
        if 0 <= index < len(self.items):
            del self.items[index]

    def get_completed_items(self) -> List[TodoItem]:
        """获取已完成事项"""
        return [item for item in self.items if item.completed]

    def get_active_items(self) -> List[TodoItem]:
        """获取未完成事项"""
        return [item for item in self.items if not item.completed]

    def to_dict(self) -> dict:
        """序列化为字典"""
        return {
            'name': self.name,
            'items': [item.to_dict() for item in self.items]
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Project':
        """从字典反序列化"""
        project = cls(data['name'])
        project.items = [TodoItem.from_dict(item_data) for item_data in data.get('items', [])]
        return project