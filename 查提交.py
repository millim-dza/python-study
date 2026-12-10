import requests

url = "https://api.github.com/repos/millim-dza/python-study/commits"
r = requests.get(url)

print("状态码：", r.status_code)

data = r.json()
print("一共", len(data), "个提交")

for c in data:
    print(c["commit"]["message"])