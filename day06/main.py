import math
from collections import deque
from typing import NamedTuple

import networkx as nx


class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Point) -> Point:
        return Point(self.x - other.x, self.y - other.y)

    def up(self):
        return Point(self.x, self.y - 1)
    def down(self):
        return Point(self.x, self.y + 1)
    def left(self):
        return Point(self.x - 1, self.y)
    def right(self):
        return Point(self.x + 1, self.y)


graph = nx.Graph()
with open("input") as f:
    for line in f.readlines():
        line = line.strip()
        node, connections = line.split("-")
        connections = connections.split(",")
        if node not in graph:
            graph.add_node(node)
        for edge in connections:
            graph.add_edge(node, edge)
print("Part 1:", nx.center(graph)[0])

corners = list([x for x in graph.nodes() if len(list(graph.neighbors(x))) == 2 ])

for corner in corners:
    for neighbors in [list(graph.neighbors(corner))[::-1], list(graph.neighbors(corner))]:
        point_to_node = dict()
        point_to_node[Point(0, 0)] = corner
        node_to_point = dict()
        node_to_point[corner] = Point(0, 0)
        node_to_point[neighbors[0]] = Point(1, 0)
        point_to_node[Point(1, 0)] = neighbors[0]
        node_to_point[neighbors[1]] = Point(0, 1)
        point_to_node[Point(0, 1)] = neighbors[1]
        current = neighbors[0]
        square_size = int(math.sqrt(graph.number_of_nodes()))
        for y in range(square_size-1):
            for x in range(square_size):
                current_pos = Point(x, y)
                current_node = point_to_node[current_pos]
                neighbors = set(graph.neighbors(current_node))
                unplaced_neighbors = neighbors - set(node_to_point.keys())
                if not unplaced_neighbors:
                    continue
                if x == 0:
                    unplaced_node = unplaced_neighbors.pop()
                    node_to_point[unplaced_node] = current_pos.down()
                    point_to_node[current_pos.down()] = unplaced_node
                else:
                    lower_left_pos = current_pos.left().down()
                    lower_left_node = point_to_node[lower_left_pos]
                    shared_unplaced_node = (unplaced_neighbors & set(graph.neighbors(lower_left_node))).pop()
                    node_to_point[shared_unplaced_node] = current_pos.down()
                    point_to_node[current_pos.down()] = shared_unplaced_node
                    unplaced_neighbors.remove(shared_unplaced_node)
                if unplaced_neighbors:
                    right_node = unplaced_neighbors.pop()
                    node_to_point[right_node] = current_pos.right()
                    point_to_node[current_pos.right()] = right_node
        node_width = max(len(n) for n in node_to_point.keys())
        # for y in range(square_size):
        #     print('--'.join(point_to_node[Point(x, y)] for x in range(square_size)))
        # print('**********')
        offset = Point(47,30) - node_to_point['1']
        node_to_point_offset = {n: p+offset for n,p in node_to_point.items()}
        if node_to_point_offset['2'] == Point(29, 59) and node_to_point_offset['3'] == Point(56, 35):
            print(f'Part 2: {node_to_point_offset['2026'].x},{node_to_point_offset['2026'].y}')
