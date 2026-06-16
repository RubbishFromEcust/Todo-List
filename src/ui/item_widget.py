"""
单个待办事项行组件
"""

import tkinter as tk
from tkinter import ttk


class ItemWidget(ttk.Frame):
    """单个待办事项的 UI 行"""

    def __init__(self, parent, item_text: str, completed: bool = False,
                 on_toggle=None, on_delete=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_toggle = on_toggle
        self.on_delete = on_delete

        # 复选框
        self.var = tk.BooleanVar(value=completed)
        self.cb = ttk.Checkbutton(
            self, variable=self.var,
            command=self._handle_toggle
        )
        self.cb.pack(side=tk.LEFT)

        # 文本标签
        self.label = tk.Label(
            self, text=item_text, anchor=tk.W,
            font=('Arial', 10)
        )
        self.label.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 删除按钮
        self.delete_btn = ttk.Button(
            self, text="×", width=2,
            command=self._handle_delete
        )
        self.delete_btn.pack(side=tk.RIGHT)

        # 初始化样式
        self._update_style()

    def _handle_toggle(self):
        self._update_style()
        if self.on_toggle:
            self.on_toggle()

    def _handle_delete(self):
        if self.on_delete:
            self.on_delete()

    def _update_style(self):
        """根据完成状态更新文字样式"""
        if self.var.get():
            self.label.config(fg='gray', font=('Arial', 10, 'overstrike'))
        else:
            self.label.config(fg='black', font=('Arial', 10))