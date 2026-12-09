from pathlib import Path
import random
file_path = Path(__file__).resolve().parent / "input747.txt"
with open(file_path, "rt", encoding="utf-8") as file:
    lines = [line.rstrip("\r\n") for line in file if line.strip()]
print(random.choice(lines))