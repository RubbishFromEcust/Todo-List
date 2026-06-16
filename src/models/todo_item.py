"""
TodoItem 数据模型
"""


class TodoItem:
    """单个待办事项"""

    def __init__(self, text: str, completed: bool = False):
        self.text = text
        self.completed = completed

    def to_dict(self) -> dict:
        """序列化为字典"""
        return {
            'text': self.text,
            'completed': self.completed
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'TodoItem':
        """从字典反序列化"""
        return cls(data['text'], data.get('completed', False))

    def toggle(self) -> None:
        """切换完成状态"""
        self.completed = not self.completed