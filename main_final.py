import re

with open("data.txt", "w") as f:
    f.write("Python is easy and Python is powerful")

with open("data.txt", "r") as f:
    s = f.read().lower()

words = re.findall(r'\b\w+\b', s)

for w in set(words):
    if words.count(w) > 1:
        print(w, words.count(w))