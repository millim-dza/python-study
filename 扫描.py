import os

权重 = {
    "agent": 20,
    "ai应用": 10,
    "独立开发": 10,
    "上线": 10,
    "部署": 10,
    "python": 3,
    "cursor": 3,
    "工作流": 3,
    "rag": 3,
    "api": 3,
    "大模型": 3,
    "提示词": 3,
}

total = sum(权重.values())

def score_jd(text):
    text = text.lower()
    score = 0
    for 词, 分 in 权重.items():
        if 词 in text:
            score = score + 分
    return score

results = []

for 文件名 in os.listdir("jobs"):
    if 文件名.endswith(".txt"):
        with open("jobs/" + 文件名, encoding="utf-8") as f:
            text = f.read()
        results.append((score_jd(text), 文件名))

results.sort(reverse=True)

for s, 文件名 in results:
    print(round(s / total * 100), "%", 文件名)