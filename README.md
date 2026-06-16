# Todo List Manager

基于 Python Tkinter 的轻量级桌面待办事项管理应用。

## 特性

- 零外部依赖，仅使用 Python 标准库
- 多项目支持，分类管理任务
- 本地 JSON 文件存储，数据私密
- 勾选完成项自动虚化（灰色+删除线）
- 一键折叠/展开已完成项

## 快速开始

### 环境要求

- Python 3.6+

### 安装与运行

git clone https://github.com/你的用户名/todo-list-app.git
cd todo-list-app
python main.py

## 使用说明

### 项目管理
- 点击 `+` 创建新项目
- 下拉框切换项目
- 点击 `-` 删除当前项目

### 事项管理
- 底部输入框输入内容，点击"添加"
- 勾选复选框标记完成
- 点击 `×` 删除事项
- 点击"折叠已完成"隐藏已完成项

## 项目结构

todo_list_app/
├── main.py              # 入口文件
├── src/
│   ├── models/          # 数据模型
│   ├── services/        # 业务逻辑
│   └── ui/              # 用户界面
└── data/                # 存档文件

## 许可

MIT