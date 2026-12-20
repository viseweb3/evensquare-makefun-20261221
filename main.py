"""Sum of squares of the even integers in the input line.

Exact Python integers throughout, so 1,000-digit values, negatives and
zero all behave; odd integers are skipped.
"""
import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

total = sum(x * x for x in map(int, data.split()) if x % 2 == 0)

os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "w") as f:
    f.write(str(total) + "\n")
