"""
常量定义
"""

import os

# 数据文件路径（相对于项目根目录）
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data')
DATA_FILE = os.path.join(DATA_DIR, 'todo_list_data.json')

# 窗口默认配置
DEFAULT_WIDTH = 400
DEFAULT_HEIGHT = 600
MIN_WIDTH = 300
MIN_HEIGHT = 400

# 应用标题
APP_TITLE = "Todo List Manager"