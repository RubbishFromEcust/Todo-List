"""
顶部项目选择与管理部门
"""

import tkinter as tk
from tkinter import ttk, messagebox


class ProjectSelector(ttk.Frame):
    """项目选择器组件"""

    def __init__(self, parent, on_select=None, on_add=None, on_delete=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_select = on_select
        self.on_add = on_add
        self.on_delete = on_delete

        # 项目下拉框
        self.project_var = tk.StringVar()
        self.combo = ttk.Combobox(self, textvariable=self.project_var, state='readonly')
        self.combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.combo.bind('<<ComboboxSelected>>', self._handle_select)

        # 添加/删除按钮
        ttk.Button(self, text="+", width=3, command=self._handle_add).pack(side=tk.LEFT, padx=2)
        ttk.Button(self, text="-", width=3, command=self._handle_delete).pack(side=tk.LEFT, padx=2)

    def _handle_select(self, event):
        if self.on_select:
            self.on_select(self.project_var.get())

    def _handle_add(self):
        if self.on_add:
            self.on_add()

    def _handle_delete(self):
        if not self.project_var.get():
            messagebox.showwarning("警告", "请先选择一个项目！")
            return
        if self.on_delete:
            self.on_delete()

    def update_projects(self, names: list, current_name: str = None):
        """更新下拉框项目列表"""
        self.combo['values'] = names
        if current_name:
            self.combo.set(current_name)
        elif names:
            self.combo.set(names[0])