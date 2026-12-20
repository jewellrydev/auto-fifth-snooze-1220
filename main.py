import os

LINE = "That's five. Last night you set me for 6:30 like a new person; now you're negotiating from inside the blanket like a hostage."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
