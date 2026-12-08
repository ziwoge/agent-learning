"""第 2 周练习：最小的一次大模型调用。

运行：
    cd D:\\新项目\\agent-learning
    D:\\新项目\\妹妹台账\\.venv\\Scripts\\python.exe chat.py
"""
import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("DEEPSEEK_API_KEY")
print("读到了吗：", bool(key), "长度：", len(key or ""))