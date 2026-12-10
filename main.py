import json

with open("menu.json", encoding="utf-8") as f:
    data = json.load(f)

print(data)