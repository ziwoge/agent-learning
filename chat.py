"""第 2 周练习：最小的一次大模型调用。

运行：
    cd D:\\新项目\\agent-learning
    D:\\新项目\\妹妹台账\\.venv\\Scripts\\python.exe chat.py
"""
import os
from pyexpat.errors import messages
from dotenv import load_dotenv

load_dotenv()
base_url = os.getenv("DEEPSEEK_BASE_URL")
url = base_url.rstrip("/") + "/chat/completions"
model = os.getenv("DEEPSEEK_MODEL")
key = os.getenv("DEEPSEEK_API_KEY")
print("读到了吗：", bool(key), "长度：", len(key or ""))
print("Base URL：", url)
print("Model：", model)
print("Key：", key[:6] if key else None)
import httpx
headers={
    "Authorization": "Bearer " + key,#Bearer 需要空格
    "Content-Type": "application/json",
}

paylaod={
    "model": model,
    "messages": [
        {"role": "user", "content": "你好，请用一句话介绍你自己。"}
    ],
}
print("请求头：",{ "Authorization":"Bearer " + key[:6] + "...", "Content-Type":headers["Content-Type"] })
print("请求体：", paylaod)
print("实际请求:", url)
resp = httpx.post(url, headers=headers, json=paylaod,timeout=60)
print("响应状态码：", resp.status_code)
print("原始响应", resp.text[:300])
data = resp.json()
reply=data["choices"][0]["message"]["content"]
print("模型回复：", reply)
def chat(message):
    headers={
    "Authorization": "Bearer " + key,#Bearer 需要空格
    "Content-Type": "application/json",
    }

    paylaod={
    "model": model,
    "messages": messages,
    }
    resp = httpx.post(url, headers=headers, json=paylaod,timeout=60)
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
    #messages.append({"role": "assistant", "content": reply})