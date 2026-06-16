"""
底部待办事项添加栏
"""

import tkinter as tk
from tkinter import ttk


class AddItemBar(ttk.Frame):
    """底部添加栏组件"""

    def __init__(self, parent, on_add=None, on_toggle_completed=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.on_add = on_add
        self.on_toggle_completed = on_toggle_completed

        # 折叠按钮
        self.toggle_btn = ttk.Button(
            self, text="折叠已完成",
            command=self._handle_toggle
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=(0, 5))

        # 输入框
        self.entry = ttk.Entry(self)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.entry.bind("<Return>", lambda e: self._handle_add())

        # 添加按钮
        ttk.Button(self, text="添加", command=self._handle_add).pack(side=tk.RIGHT)

    def _handle_add(self):
        text = self.entry.get().strip()
        if text and self.on_add:
            self.on_add(text)
            self.entry.delete(0, tk.END)

    def _handle_toggle(self):
        if self.on_toggle_completed:
            showing = self.on_toggle_completed()
            self.toggle_btn.config(
                text="折叠已完成" if showing else "显示已完成"
            )

    def reset_toggle_button(self, showing: bool):
        """重置折叠按钮文字"""
        self.toggle_btn.config(
            text="折叠已完成" if showing else "显示已完成"
        )