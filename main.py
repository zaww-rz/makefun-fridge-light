import os

ENTRY = "I lit up at 3 a.m. as you ate your wife's labeled chicken burrito — 'oops, wrong one'; at breakfast the cat gets blamed for an accident that added hot sauce."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
