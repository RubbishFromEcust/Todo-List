"""
Todo List 桌面应用 - 程序入口
"""

import tkinter as tk
from src.ui.app_window import AppWindow

def main():
    root = tk.Tk()
    app = AppWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()