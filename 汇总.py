import time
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
    for 第几次 in range(3):
        try:
            r = requests.post(url, headers=headers, json=body, timeout=60)
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"]
            else:
                print("状态码不对：", r.status_code)
        except Exception as e:
            print("第", 第几次 + 1, "次失败了：", e)
        time.sleep(3)
    return "试了三次都没成功"

全部 = ""

for 文件名 in os.listdir("jobs"):
    if 文件名.endswith(".txt"):
        jd = open("jobs/" + 文件名, encoding="utf-8").read()
        全部 = 全部 + "\n\n### " + 文件名 + "\n" + jd

问题 = "下面是三个岗位的 JD：" + 全部 + "\n\n请回答三件事：1) 这三个岗位共同要求的技能是什么？取交集，最多 5 条 2) 只有一两个岗位要求的，单独列出来 3) 我是大专毕业、零基础、准备 8 周冲刺的人，按优先级说出我该先学的 3 条技能，并说明为什么"

答案 = 问ai(问题)

print(答案)

f = open("交集.md", "w", encoding="utf-8")
f.write(答案)
f.close()

print("\n\n已写入：交集.md")