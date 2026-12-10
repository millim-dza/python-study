import os
import requests

key = open("key.txt", encoding="utf-8").read().strip()

url = "https://api.deepseek.com/chat/completions"

headers = {
    "Authorization": "Bearer " + key,
    "Content-Type": "application/json",
}

def 问ai(问题):
    body = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "你是帮大专毕业生找工作的顾问。回答要短、要具体、别客套。"},
            {"role": "user", "content": 问题},
        ],
    }
    r = requests.post(url, headers=headers, json=body)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    else:
        return "出错了，状态码：" + str(r.status_code) + "\n" + r.text

结果 = ""

for 文件名 in os.listdir("jobs"):
    if 文件名.endswith(".txt"):
        print("正在分析：", 文件名)
        jd = open("jobs/" + 文件名, encoding="utf-8").read()
        问题 = "下面是岗位 JD：\n\n" + jd + "\n\n请回答三件事：1) 这个岗位真正在招什么人 2) 我该补哪 3 个技能 3) 有什么坑"
        答案 = 问ai(问题)
        结果 = 结果 + "\n\n## " + 文件名 + "\n\n" + 答案

f = open("岗位分析.md", "w", encoding="utf-8")
f.write(结果)
f.close()

print("写完了：岗位分析.md")