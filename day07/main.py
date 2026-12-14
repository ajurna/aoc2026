from collections import deque
from traceback import print_tb
from typing import NamedTuple

queue = deque()
area = dict()

class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

class From(NamedTuple):
    node: str
    from_node: str
    distance: Point

class Between(NamedTuple):
    node: str
    from_node: str
    to_node: str

with open('input') as f:
    for line in f.readlines():
        if 'at' in line:
            node, *_, coords = line.split(' ')
            x,y = coords.split(',')
            area[node] = Point(int(x), int(y))
        elif 'from' in line:
            # B is +17,-161 from A
            node, _, coords, _, from_node = line.strip().split(' ')
            distance = Point(int(coords.split(',')[0]), int(coords.split(',')[1]))
            queue.append(From(node, from_node, distance))
        else:
            node, _, _, from_node, _, to_node = line.strip().split(' ')
            queue.append(Between(node, from_node, to_node))

while queue:
    if 'SHOVEL' in area and 'X' in area:
        break
    item = queue.popleft()
    if isinstance(item, From):
        if item.from_node not in area:
            queue.append(item)
            continue
        print("added node: ", item.node)
        area[item.node] = area[item.from_node] + item.distance
    else:
        if not (item.from_node in area and item.to_node in area):
            queue.append(item)
            continue
        node1 = area[item.from_node]
        node2 = area[item.to_node]
        dx = abs(node1.x - node2.x)
        dy = abs(node1.y - node2.y)
        print("added node: ", item.node)
        area[item.node] = Point(max(node1.x, node2.x) - dx//2, max(node1.y, node2.y) - dy//2)

print(area['SHOVEL'])
print(area['X'])
print(queue)