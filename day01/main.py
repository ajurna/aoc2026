from collections import Counter
from functools import reduce
with open("input01.txt") as f:
    data = [int(l.strip()) for l in f.readlines()]
# test input
#data = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

counted = Counter(data)
print("Part 1:", reduce(lambda x, y: x*y, [i[0] for i in counted.most_common(3)]))
# 169: 2, 919: 1, 868: 1
ldata = list(counted.items())
ldata.sort(key=lambda x: x[1])
print("Part 2:", reduce(lambda x, y: x*y, [i[0] for i in ldata[:3]]))