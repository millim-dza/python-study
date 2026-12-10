import requests

# 第一步：把钥匙读进来
key = open("key.txt", encoding="utf-8").read().strip()

if not key.startswith("sk-"):
    print("key.txt 里还没有真正的 key。")
    print("去 platform.deepseek.com 创建，把那串 sk- 开头的粘进 key.txt")
    exit()

# 第二步：说明这个地址、我是谁、我要说什么
url = "https://api.deepseek.com/chat/completions"

headers = {
    "Authorization": "Bearer " + key,
    "Content-Type": "application/json",
}

body = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "user", "content": "我是大专毕业、零基础学编程第三天，想三个月内找到郑州的 AI 应用开发工作。你觉得我最该先学什么？说三条，别废话。"}
    ],
}

# 第三步：送出去，等回复
r = requests.post(url, headers=headers, json=body)

print("状态码：", r.status_code)

if r.status_code == 200:
    data = r.json()
    print(data["choices"][0]["message"]["content"])
else:
    print(r.text)
