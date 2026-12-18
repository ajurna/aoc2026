from collections import defaultdict, deque
from heapq import heappush, heappop
from typing import NamedTuple, Iterable


class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: 'Point') -> 'Point':
        return Point(self.x + other.x, self.y + other.y)

    def up(self):
        return Point(self.x, self.y - 1)
    def down(self):
        return Point(self.x, self.y + 1)
    def left(self):
        return Point(self.x - 1, self.y)
    def right(self):
        return Point(self.x + 1, self.y)

    def orthogonal(self):
        return self.up(), self.down(), self.left(), self.right()

class QueueItem(NamedTuple):
    node: Point
    distance: int

area = defaultdict(lambda: '#')
shelters = set()
batches = []
batch = []
with open("input") as f:
    raw_data = f.readlines()
    for y in range(len(raw_data)):
        if len(raw_data[y].strip()) == 0:
            batches.append(batch)
            batch = []
        for x in range(len(raw_data[y])):
            area[Point(x, y)] = raw_data[y][x]
            if raw_data[y][x] == '@':
                batch.append(Point(x, y))
            if raw_data[y][x] == 'S':
                shelters.add(Point(x, y))
    batches.append(batch)

# Distance from every path cell to its nearest shelter, via one multi-source
# BFS. Wall rows separate the regions, so distances never leak between them.
dist = {}
_dq = deque((s, 0) for s in shelters)
while _dq:
    node, d = _dq.popleft()
    if node in dist:
        continue
    dist[node] = d
    for nxt in node.orthogonal():
        if area[nxt] != '#' and nxt not in dist:
            _dq.append((nxt, d + 1))

def bfs(start, ends, area_data):
    queue = deque([QueueItem(start, 0)])
    explored = set()
    while queue:
        node, distance = queue.popleft()
        if node in ends:
            return distance
        explored.add(node)
        for next_node in node.orthogonal():
            if area_data[next_node] != '#' and next_node not in explored:
                queue.append(QueueItem(next_node, distance + 1))
    raise Exception('No path found')

def astar(starts: Iterable[Point], ends, area_data):
    # Every instruction goes to all robots at once, so the group cannot be
    # sheltered before its slowest robot is: h = max distance-to-shelter over
    # the robots is an admissible (and consistent) bound on moves remaining.
    heap = [(max(dist[n] for n in starts), 0, tuple(starts))]
    closed = set()
    while heap:
        _, g, nodes = heappop(heap)
        if nodes in closed:
            continue
        closed.add(nodes)
        if set(nodes).issubset(ends):
            return g
        up_move = tuple(n.up() if area_data[n.up()] != '#' else n for n in nodes)
        down_move = tuple(n.down() if area_data[n.down()] != '#' else n for n in nodes)
        left_move = tuple(n.left() if area_data[n.left()] != '#' else n for n in nodes)
        right_move = tuple(n.right() if area_data[n.right()] != '#' else n for n in nodes)
        for nxt in (up_move, down_move, left_move, right_move):
            if nxt not in closed:
                heappush(heap, (g + 1 + max(dist[n] for n in nxt), g + 1, nxt))
    raise Exception('No path found')


total_score = 1
for robots in batches:
    batch_score = 0
    for robot in robots:
        batch_score += bfs(robot, shelters, area)
    total_score *= batch_score
print("Part 1:", total_score)
total_score = 1
for batch in batches:
    batch_score = astar(batch, shelters, area)
    total_score *= batch_score
print("Part 1:", total_score)