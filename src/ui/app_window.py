"""
主应用窗口
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from .project_selector import ProjectSelector
from .todo_list_view import TodoListView
from .add_item_bar import AddItemBar
from ..services.project_manager import ProjectManager


class AppWindow:
    """主应用窗口控制器"""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Todo List Manager")
        self.root.geometry("400x600")
        self.root.minsize(300, 400)

        # 初始化服务
        self.manager = ProjectManager()
        self.manager.load()

        # 构建 UI
        self._setup_ui()

        # 初始渲染
        self._refresh()

        # 绑定关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)

    def _setup_ui(self):
        """构建界面布局"""
        # 顶部：项目选择器
        self.project_selector = ProjectSelector(
            self.root,
            on_select=self._on_project_select,
            on_add=self._on_project_add,
            on_delete=self._on_project_delete
        )
        self.project_selector.pack(fill=tk.X, padx=5, pady=5)

        # 中间：待办列表视图
        self.list_view = TodoListView(self.root)
        self.list_view.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # 底部：添加栏
        self.add_bar = AddItemBar(
            self.root,
            on_add=self._on_item_add,
            on_toggle_completed=self._on_toggle_completed
        )
        self.add_bar.pack(fill=tk.X, padx=5, pady=5)

    def _refresh(self):
        """全局刷新"""
        # 更新项目选择器
        names = self.manager.get_project_names()
        current = self.manager.current_project.name if self.manager.current_project else None
        self.project_selector.update_projects(names, current)

        # 刷新列表视图
        self.list_view.refresh(
            self.manager.current_project,
            on_toggle=self._on_item_toggle,
            on_delete=self._on_item_delete
        )

    def _on_project_select(self, name):
        self.manager.select_project(name)
        self.add_bar.reset_toggle_button(self.list_view.show_completed)
        self._refresh()

    def _on_project_add(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("新建项目")
        dialog.geometry("300x100")
        dialog.transient(self.root)
        dialog.grab_set()

        ttk.Label(dialog, text="项目名称:").pack(pady=5)
        entry = ttk.Entry(dialog)
        entry.pack(pady=5)
        entry.focus()

        def create():
            name = entry.get().strip()
            if name:
                if self.manager.create_project(name):
                    self._refresh()
                    dialog.destroy()
                else:
                    messagebox.showwarning("警告", "项目名称已存在！")

        entry.bind("<Return>", lambda e: create())
        ttk.Button(dialog, text="创建", command=create).pack(pady=5)

    def _on_project_delete(self):
        if self.manager.current_project:
            if messagebox.askyesno(
                    "确认删除",
                    f"确定要删除项目 '{self.manager.current_project.name}' 吗？\n所有待办事项将被删除。"
            ):
                self.manager.delete_project(self.manager.current_project)
                self._refresh()

    def _on_item_add(self, text):
        self.manager.add_item(text)
        self._refresh()

    def _on_item_toggle(self, index):
        self.manager.toggle_item(index)
        self._refresh()

    def _on_item_delete(self, index):
        if messagebox.askyesno("确认删除", "确定要删除这个待办事项吗？"):
            self.manager.delete_item(index)
            self._refresh()

    def _on_toggle_completed(self):
        showing = self.list_view.toggle_completed_visibility()
        self._refresh()
        return showing

    def _on_closing(self):
        self.manager.save()
        self.root.destroy()