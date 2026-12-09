"""第 2 周练习：最小的一次大模型调用。

运行：
    cd D:\\新项目\\agent-learning
    D:\\新项目\\妹妹台账\\.venv\\Scripts\\python.exe chat.py
"""
import os
from dotenv import load_dotenv

load_dotenv()
base_url = os.getenv("DEEPSEEK_BASE_URL")
url = base_url.rstrip("/") + "/chat/completions"
model = os.getenv("DEEPSEEK_MODEL")
key = os.getenv("DEEPSEEK_API_KEY")

import httpx

def chat(messages):
    headers={
    "Authorization": "Bearer " + key,#Bearer 需要空格
    "Content-Type": "application/json",
    }

    payload={
    "model": model,
    "messages": messages,
    }
    resp = httpx.post(url, headers=headers, json=payload,timeout=60)
    return resp.json()["choices"][0]["message"]["content"]

messages=[]
print("输入 exit 退出")
while True:
    text=input("你：").strip()
    if not text:
        continue
    if text.lower() == "exit":
        break
    messages.append({"role": "user", "content": text})
    reply=chat(messages)
    print("模型：", reply)
    messages.append({"role": "assistant", "content": reply})
    print("（历史条数：", len(messages), "）")