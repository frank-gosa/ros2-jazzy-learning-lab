import math
from collections import deque

DIRECTIONS = {"UP": (0, 1), "DOWN": (0, -1), "LEFT": (-1, 0), "RIGHT": (1, 0)}

def final_heading(initial, commands):
    headings = "NESW"
    i = headings.index(initial)
    for command in commands:
        if command == "L":
            i = (i - 1) % 4
        elif command == "R":
            i = (i + 1) % 4
    return headings[i]

def move_robots(positions, commands):
    positions = dict(positions)
    for robot, direction, steps in commands:
        x, y = positions[robot]
        dx, dy = DIRECTIONS[direction]
        positions[robot] = (x + dx * steps, y + dy * steps)
    return positions

def collision_detected(positions, commands):
    positions = dict(positions)
    if positions["R1"] == positions["R2"]:
        return True
    for robot, direction, steps in commands:
        other = "R2" if robot == "R1" else "R1"
        x, y = positions[robot]
        ox, oy = positions[other]
        dx, dy = DIRECTIONS[direction]
        nx, ny = x + dx * steps, y + dy * steps
        if dx == 0 and ox == x and min(y, ny) <= oy <= max(y, ny):
            return True
        if dy == 0 and oy == y and min(x, nx) <= ox <= max(x, nx):
            return True
        positions[robot] = (nx, ny)
    return False

def shortest_path(rows, cols, start, goal, obstacles):
    # Coordinates are (row, column), indexed from zero.
    blocked = set(obstacles)
    def valid(p):
        return 0 <= p[0] < rows and 0 <= p[1] < cols and p not in blocked
    if not valid(start) or not valid(goal):
        return -1
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        (r, c), distance = queue.popleft()
        if (r, c) == goal:
            return distance
        for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
            p = (r + dr, c + dc)
            if valid(p) and p not in seen:
                seen.add(p)
                queue.append((p, distance + 1))
    return -1

def assign_tasks(positions, targets):
    positions = list(positions)
    chosen, total = [], 0
    for tx, ty in targets:
        distances = [abs(x-tx) + abs(y-ty) for x,y in positions]
        i = min(range(len(positions)), key=lambda j: (distances[j], j))
        chosen.append(i + 1)
        total += distances[i]
        positions[i] = (tx, ty)
    return chosen, total

def differential_odometry(x, y, theta, left, right, wheel_base):
    if wheel_base <= 0:
        raise ValueError("wheel_base must be positive")
    ds = (left + right) / 2
    dtheta = (right - left) / wheel_base
    return (x + ds * math.cos(theta + dtheta/2),
            y + ds * math.sin(theta + dtheta/2),
            theta + dtheta)

def turn_to_goal(x, y, heading_deg, gx, gy):
    dx, dy = gx-x, gy-y
    angle = math.degrees(math.atan2(dy,dx)) - heading_deg
    while angle > 180:
        angle -= 360
    while angle < -180:
        angle += 360
    return math.hypot(dx,dy), angle
