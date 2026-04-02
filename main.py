#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AI试题生成机 - 主程序入口
"""

import sys
import os

# 添加当前目录到Python路径，确保模块能被正确导入
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import MainWindow

def main():
    """主函数"""
    try:
        # 初始化主窗口
        app = MainWindow()
        
        # 启动应用程序主循环
        app.run()
        
    except Exception as e:
        print(f"应用程序启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()