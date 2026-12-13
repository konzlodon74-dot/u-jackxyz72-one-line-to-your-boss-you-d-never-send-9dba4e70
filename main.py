import os

LINE = "Your Friday 6:02pm 'quick question' ate my weekend and final_v9_REAL_FINAL is still broken, so congratulations: you are now the on-call engineer."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
