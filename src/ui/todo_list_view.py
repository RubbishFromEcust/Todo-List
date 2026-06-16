"""
待办事项列表视图（Canvas + 滚动条）
"""

import tkinter as tk
from tkinter import ttk
from .item_widget import ItemWidget


class TodoListView(ttk.Frame):
    """可滚动的待办事项列表"""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.item_widgets = []  # 保存 ItemWidget 引用
        self.show_completed = True

        # 创建 Canvas 和滚动条
        self.canvas = tk.Canvas(self, bg='white')
        self.scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # 鼠标滚轮支持
        self.canvas.bind("<Enter>", self._bind_mousewheel)
        self.canvas.bind("<Leave>", self._unbind_mousewheel)
        self.canvas.bind('<Configure>', self._on_canvas_configure)

    def _bind_mousewheel(self, event):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _unbind_mousewheel(self, event):
        self.canvas.unbind_all("<MouseWheel>")

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(
            self.canvas.find_withtag("all")[0] if self.canvas.find_withtag("all") else 1,
            width=event.width
        )

    def refresh(self, project, on_toggle, on_delete):
        """根据项目数据刷新列表显示"""
        # 清除旧组件
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.item_widgets.clear()

        if not project:
            return

        # 项目标题
        ttk.Label(
            self.scrollable_frame,
            text=f"项目: {project.name}",
            font=('Arial', 12, 'bold')
        ).pack(anchor=tk.W, pady=(5, 10))

        # 渲染待办事项
        for i, item in enumerate(project.items):
            if item.completed and not self.show_completed:
                continue

            widget = ItemWidget(
                self.scrollable_frame,
                item_text=item.text,
                completed=item.completed,
                on_toggle=lambda idx=i: on_toggle(idx),
                on_delete=lambda idx=i: on_delete(idx)
            )
            widget.pack(fill=tk.X, pady=2)
            self.item_widgets.append(widget)

        # 滚动到底部
        self.canvas.yview_moveto(1.0)

    def toggle_completed_visibility(self) -> bool:
        """切换已完成项的显示/隐藏，返回新状态"""
        self.show_completed = not self.show_completed
        return self.show_completed