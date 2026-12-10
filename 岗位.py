import time
import sys
import os
import requests

if len(sys.argv) < 2:
    print("用法：python 岗位.py jobs/04_xxx.txt")
    sys.exit()

路径 = sys.argv[1]

if not os.path.exists(路径):
    print("找不到文件：", 路径)
    sys.exit()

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

jd = open(路径, encoding="utf-8").read()

问题 = "下面是岗位 JD：\n\n" + jd + "\n\n请回答三件事：1) 这个岗位真正在招什么人 2) 我该补哪 3 个技能 3) 有什么坑"

答案 = 问ai(问题)

print(答案)

f = open("分析记录.md", "a", encoding="utf-8")
f.write("\n\n## " + 路径 + "\n\n" + 答案)
f.close()

print("\n已追加到：分析记录.md")