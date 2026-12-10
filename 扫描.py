import os

must = ["agent", "ai应用", "独立开发", "上线", "部署"]
plus = ["python", "cursor", "工作流", "rag", "api", "大模型", "提示词"]
total = 10 * len(must) + 3 * len(plus)

def score_jd(text):
    text = text.lower()
    score = 0
    for w in must:
        if w in text:
            score = score + 10
    for w in plus:
        if w in text:
            score = score + 3
    return score

results = []

for 文件名 in os.listdir("jobs"):
    if 文件名.endswith(".txt"):
        f = open("jobs/" + 文件名, encoding="utf-8")
        text = f.read()
        f.close()
        s = score_jd(text)
        results.append((s, 文件名))

results.sort(reverse=True)

print("==== 岗位排行 ====")
for s, 文件名 in results:
    print(round(s / total * 100), "%", 文件名)