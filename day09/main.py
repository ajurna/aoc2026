from collections import deque
from functools import lru_cache

data = []

ORTH = ((0,-1), (0,1), (-1,0),(1,0))

def print_circuit(c):
    for l in c:
        print(''.join(l))

with open("input") as f:
    for line in f.readlines():
        data.append(list(line.strip()))

line_length = len(data[0])+2
data = [['#']+l+['#'] for l in data]
data.insert(0, ['#'] * line_length)
data.append(['#'] * line_length)
print_circuit(data)
queue = deque()
for y in range(len(data)):
    for x in range(len(data[y])):
        if data[y][x] == '.':
            queue.append((x, y))

lookup ={
    #north
    True: {
        # South
        True:{
            # East
            False: {
                # West
                False: '|'
            }
        },
        False: {
            True:{
                False: 'J'
            },
            False: {
                True: 'L'
            }
        }
    },
    False: {
        True:{
            True: {
                False: '7'
            },
            False: {
                True: 'F'
            }
        },
        False: {
            True: {
                True: '-'
            }
        }
    }
}

@lru_cache
def possible_traces(north_tile, south_tile, east_tile, west_tile):
    possible_traces = []
    forced_traces = []
    if east_tile in ['.', '-', 'F', 'L'] and west_tile in ['.', '-', '7', 'J']:
        possible_traces.append('-')
        if east_tile in ['-', 'F', 'L'] and west_tile in ['-', '7', 'J']:
            forced_traces.append('-')
    if north_tile in ['.', '|', 'F', '7'] and south_tile in ['.', '|', 'L', 'J']:
        possible_traces.append('|')
        if north_tile in ['|', 'F', '7'] and south_tile in ['|', 'L', 'J']:
            forced_traces.append('|')
    if west_tile in ['.', '-', '7', 'J'] and south_tile in ['.', '|', 'L', 'J']:
        possible_traces.append('F')
        if west_tile in ['-', '7', 'J'] and south_tile in ['|', 'L', 'J']:
            forced_traces.append('F')
    if east_tile in ['.', '-', 'F', 'L'] and south_tile in ['.', '|', 'L', 'J']:
        possible_traces.append('7')
        if east_tile in ['-', 'F', 'L'] and south_tile in ['|', 'L', 'J']:
            forced_traces.append('7')
    if north_tile in ['.', '|', 'F', '7'] and west_tile in ['.', '-', '7', 'J']:
        possible_traces.append('L')
        if north_tile in ['|', 'F', '7'] and west_tile in ['-', '7', 'J']:
            forced_traces.append('L')
    if north_tile in ['.', '|', 'F', '7'] and east_tile in ['.', '-', 'F', 'L']:
        possible_traces.append('J')
        if north_tile in ['|', 'F', '7'] and east_tile in ['-', 'F', 'L']:
            forced_traces.append('J')
    if len(forced_traces) > 1:
        raise Exception
    if forced_traces:
        return forced_traces[0]
    if not possible_traces:
        raise Exception
    return possible_traces



while queue:
    x, y = queue.popleft()
    if data[y][x] != '.':
        continue
    if y == 3 and x == 7:
        print(x,y)
    north_tile, south_tile, east_tile, west_tile = [data[y+j][x+i] for i,j in  ORTH]
    options = possible_traces(north_tile, south_tile, east_tile, west_tile)
    if len(options) == 1:
        data[y][x] = options[0]
        queue.extend([(x + i, y + j) for i, j in ORTH])


print_circuit(data)
print_cost = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L':11,
    'J':13,
    '#': 0,
    '.': 0
}
total = 0
for y in range(len(data)):
    for x in range(len(data[y])):
        tile = data[y][x]
        x_mod = x-1
        y_mod = y-1
        position_factor = 1 + y_mod + x_mod * 1000
        total += print_cost[tile] * position_factor
print(total)