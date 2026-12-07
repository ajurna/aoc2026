from collections import Counter, defaultdict
from functools import reduce

with open("input01.txt") as f:
    data = f.readlines()
    area = defaultdict(dict)
    max_x = 0
    max_y = 0
    area_raw = []
    for y, l in enumerate(data):
        area_raw.append([x=='#' for x in l.strip()])
        if y > max_y:
            max_y = y
        for x, char in enumerate(l.strip()):
            if x > max_x:
                max_x = x
            if char == "#":
                area[y][x] = True
            else:
                area[y][x] = False
print(area_raw)
square_count = 0
for y in range(max_y ):
    for x in range(max_x):
        if not area[y][x]:
            continue
        line: list = area_raw[y][x:]
        for i, b in enumerate(line):
            if i == 0:
                continue
            if b:
                if area[y+i].get(x,False) and area[y+i][x+i]:
                    square_count += 1

print("Part 1: ", square_count)
