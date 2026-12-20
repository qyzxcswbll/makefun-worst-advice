import os
line = "'Buy the dip,' they said in 2021. I did — the dip had a basement, and my rent money still lives down there."
print(line, flush=True)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
