import json
from datetime import datetime
import loot_box

try:
    with open("save.json", "r") as f:
        x = json.load(f)
except FileNotFoundError:
    x = {"gold": 0, "bag": [], "last_opened": ""}

gold, item = loot_box.open_box()
x["gold"] += gold
x["bag"].append(item)
x["last_opened"] = datetime.now().strftime("%Y-%m-%d %H:%M")

with open("save.json", "w") as f:
    json.dump(x, f, indent=4)


print(x['gold'])
print(x['bag'])
print(x['last_opened'])