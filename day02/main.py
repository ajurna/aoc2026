from collections import deque, Counter
with open("input01.txt") as f:
    data = [*f.read().strip()]

def def_distance(inst, wp) -> int:
    wp = deque(wp)
    distance = 0
    for point in inst:
        wp.rotate(-1)
        distance += 1
        while wp[0] != point:
            wp.rotate(-1)
            distance += 1
    return distance

# test input
# data = ['r','o','y','g','b','v']
# data = ['v','b','g','y','o','r']
# data = ['v','v','v','v','v','v']
# data = ['v','r','v','b','v','g']
# data = ['g','r','o','o','v','y','y','o','y','o']

waypoints_raw = ['r','o','y','g','b','v']
print("Part 1:", def_distance(data,waypoints_raw))

wp_count = Counter(data)
waypoints_fixed = waypoints_raw.copy()
waypoints_fixed.append(waypoints_fixed.pop(0))

fixed_data = [*wp_count[x] * x for x in waypoints_fixed[::-1]]
print("Part 2:", def_distance(fixed_data,waypoints_raw))


