from pathlib import Path
import random
file_path = Path(__file__).resolve().parent / "input748.txt"
with open(file_path, "rt", encoding="utf-8") as file:
    words = [line.rstrip("\r\n") for line in file if line.strip()]
count = random.randint(1, len(words))
sample_words = random.sample(words, count)
for word in sample_words:
    print(word)