import requests

key = open("key.txt", encoding="utf-8").read().strip()

jd = open("jobs/02_刀徒.txt", encoding="utf-8").read()

url = "https://api.deepseek.com/chat/completions"

headers = {
    "Authorization": "Bearer " + key,
    "Content-Type": "application/json",
}

body = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个帮大专毕业生找工作的顾问。回答要短、要具体、别客套。"},
        {"role": "user", "content": "下面是一个岗位的 JD。\n\n1) 这个岗位真正在招什么人？2) 我该补哪 3 个技能？3) 有什么坑？\n\n" + jd},
    ],
}

r = requests.post(url, headers=headers, json=body)

print("状态码：", r.status_code)

if r.status_code == 200:
    print(r.json()["choices"][0]["message"]["content"])
else:
    print(r.text)