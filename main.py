import json

with open("menu.json", encoding="utf-8") as f:
    data = json.load(f)

for food in data:
    name = food.get("name")
    category = food.get('category').lower()
    price = food.get("price")
    if category == "pizza":
        print(f"{name} {price}")
