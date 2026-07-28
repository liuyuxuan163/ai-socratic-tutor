#!/usr/bin/env python3
"""AI 自适应学伴 - GOAI 无界应用赛道参赛作品

基于苏格拉底教学法的 Python 编程学习助手
技术栈: LangChain + DeepSeek API + Gradio
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from src.database.db_manager import DatabaseManager


def main():
    print("=" * 50)
    print("  AI 自适应学伴 v0.1")
    print("  GOAI 无界应用 - AI+教育赛道")
    print("=" * 50)

    if not Config.validate():
        print("\n请先设置环境变量后再启动。")
        print("  1. 复制 .env.example 为 .env")
        print("  2. 在 .env 中填入你的 DEEPSEEK_API_KEY")
        print("\n3秒后退出...")
        import time
        time.sleep(3)
        return

    print("\n[1/2] 初始化数据库...")
    db = DatabaseManager()
    print("[1/2] 数据库就绪")

    print("\n[2/2] 启动 Web 界面...")
    from src.ui.gradio_app import create_ui

    demo, css = create_ui()
    print("[2/2] Web 界面就绪\n")
    print("=" * 50)
    print("  访问地址: http://localhost:7860")
    print("=" * 50)

    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        css=css,
    )


if __name__ == "__main__":
    main()
