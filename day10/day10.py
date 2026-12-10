from collections import deque
from heapq import heappop, heappush

def parse_input(input):
    regions = input.split("\n\n")
    for i,region in enumerate(regions):
        region = region.splitlines()
        for j, row in enumerate(region):
            region[j] = list(row)
        regions[i] = region
    print_regions(regions)
    return regions

def handle_lake(input):
    regions = parse_input(input)

    return_value = 1
    for region in regions:
        region_count = handle_region(region)
        return_value *= region_count
    return return_value

def handle_lake_two(input):
    regions = parse_input(input)

    return_value = 1
    for region in regions:
        region_count = handle_region_two(region)
        print(f"region count: {region_count}")
        return_value *= region_count
    return return_value

def print_regions(regions):
    for region in regions:
        print_region(region)
        print("")

def print_region(region):
    for row in region:
        print("".join(row))

def handle_region(region):
    robots = find_robots(region)
    total = 0
    for robot in robots:
        directions = handle_robot(region, robot)
        total += len(directions)
        print("Directions: "+"".join(directions))
    return total

def handle_robot(region, robot):
    queue = []
    start_moves = find_moves(region, robot, None)
    start_entry = type("Entry", (), {"i": robot, "moves": start_moves,"directions":[]})()
    queue.append(start_entry)
    while len(queue) > 0:
        entry = queue.pop(0)
        for move in entry.moves:
            directions = entry.directions.copy()
            directions.append(move[2])
            if region[move[0]][move[1]] == "S":
                return directions
            next_moves = find_moves(region, move, entry.i)
            next_entry = type("Entry", (), {"i": move, "moves": next_moves,"directions":directions})()
            queue.append(next_entry)
    raise ValueError("Robot not able to find shelter")

def handle_region_two(region):
    robots = find_robots(region)
    directions = handle_robots_two(region, robots)
    print(f"region directions: {"".join(directions)}")
    return len(directions)

def handle_robots_two(region, robots):
    start_entry = (robots, [])
    queue = deque([start_entry])
    visited_robots = {robots}
    while queue:
        robots,directions = queue.popleft()
        for move in find_moves_for_robots(region, robots):
            new_robots = move_robots(region, robots, move)
            if new_robots in visited_robots:
                continue
            new_directions = directions + [move]
            visited_robots.add(new_robots)
            if all(region[row][col] == "S" for row,col in new_robots):
                return new_directions
            queue.append((new_robots, new_directions))
    raise ValueError("Robot not able to find shelter")

def handle_robots_two_from_chatgpt(region, robots):
    """Return a shortest broadcast sequence as a list of directions."""
    commands = "UDLR"
    offsets = ((-1, 0), (1, 0), (0, -1), (0, 1))
    cell_ids = {}
    for row, line in enumerate(region):
        for col, tile in enumerate(line):
            if tile != "#":
                cell_ids[(row, col)] = len(cell_ids)
    transitions = [
        tuple(cell_ids.get((row + dr, col + dc), cell) for dr, dc in offsets)
        for (row, col), cell in cell_ids.items()
    ]

    # A single reverse BFS finds the distance from each cell to a shelter.
    distance = [-1] * len(cell_ids)
    queue = deque()
    for (row, col), cell in cell_ids.items():
        if region[row][col] == "S":
            distance[cell] = 0
            queue.append(cell)
    while queue:
        cell = queue.popleft()
        for neighbor in transitions[cell]:
            if distance[neighbor] == -1:
                distance[neighbor] = distance[cell] + 1
                queue.append(neighbor)

    start = tuple(cell_ids[robot] for robot in robots)
    if any(distance[cell] == -1 for cell in start):
        raise ValueError("Robot not able to find shelter")

    # Each broadcast can advance every robot by at most one step.
    remaining = max((distance[cell] for cell in start), default=0)
    frontier = [(remaining, remaining, start)]
    reached = {start: (0, None, None)}
    while frontier:
        estimate, remaining, state = heappop(frontier)
        cost = estimate - remaining
        if cost != reached[state][0]:
            continue
        if remaining == 0:
            directions = []
            while state != start:
                _, state, command = reached[state]
                directions.append(command)
            directions.reverse()
            return directions

        next_cost = cost + 1
        for direction, command in enumerate(commands):
            next_state = tuple(transitions[cell][direction] for cell in state)
            previous = reached.get(next_state)
            if previous is not None and previous[0] <= next_cost:
                continue
            reached[next_state] = (next_cost, state, command)
            remaining = max(distance[cell] for cell in next_state)
            heappush(frontier, (next_cost + remaining, remaining, next_state))

    raise ValueError("Robots not able to reach shelters together")
def handle_robot_dfs(region, robot):
    queue = []
    start_moves = find_moves(region, robot, None)
    start_entry = type("Entry", (), {"i": robot, "moves": start_moves,"processed":False})()
    queue.append(start_entry)
    directions = []
    while len(queue) > 0:
        entry = queue[len(queue) - 1]
        if len(entry.moves) == 0:
            queue.pop()
            if entry.processed and len(directions)> 0:
                directions.pop()
            continue
        move = entry.moves.pop()
        if entry.processed and len(directions) > 0:
            directions.pop()
        directions.append(move[2])
        entry.processed = True
        if region[move[0]][move[1]] == "S":
            return directions
        next_moves = find_moves(region, move, entry.i)
        next_entry = type("Entry", (), {"i": move, "moves": next_moves,"processed":False})()
        queue.append(next_entry)
    raise ValueError("Robot not able to find shelter")

def find_moves_for_robots(grid, robots):
    all_moves = set()
    for i in robots:
        up = (i[0]-1, i[1], 'U')
        down = (i[0]+1, i[1], 'D')
        left = (i[0], i[1]-1, 'L')
        right = (i[0], i[1]+1, 'R')
        moves = [up, down, left, right]
        for move in moves:
            if grid[move[0]][move[1]] == "S" or grid[move[0]][move[1]] == "." or grid[move[0]][move[1]] == "@" :
                all_moves.add(move[2])
    return list(all_moves)

def move_robots(grid, robots, move):
    after_robots = []
    for i in robots:
        if move == "U":
            after = (i[0]-1, i[1])
        elif move == "D":
            after = (i[0]+1, i[1])
        elif move == "L":
            after = (i[0], i[1]-1)
        elif move == "R":
            after = (i[0], i[1]+1)
        else:
            raise ValueError("Invalid move")

        # we should not have to check if the move is in bounds since the puzzles are surrounded by walls
        if after[0] < 0 or after[0] > len(grid)-1 or after[1] < 0 or after[1] > len(grid[0])-1:
            raise ValueError("Invalid move")

        if grid[after[0]][after[1]] == "#":
            # if it would move through the wall, don't move
            after_robots.append(i)
        else:
            after_robots.append(after)
    after_robots = tuple(after_robots)
    if after_robots == robots:
        raise ValueError("No robots moved, debug")
    return after_robots

def find_moves(grid, i, prev):
    up = (i[0]-1, i[1], 'U')
    down = (i[0]+1, i[1], 'D')
    left = (i[0], i[1]-1, 'L')
    right = (i[0], i[1]+1, 'R')
    moves = [up, down, left, right]
    allowed_moves = []
    for move in moves:
        if prev is not None and move[0] == prev[0] and move[1] == prev[1]:
            continue
        if move[0] < 0 or move[0] > len(grid)-1:
            continue
        if move[1] < 0 or move[1] > len(grid[0])-1:
            continue
        if grid[move[0]][move[1]] == "S" or grid[move[0]][move[1]] == "." or grid[move[0]][move[1]] == "@" :
            allowed_moves.append(move)
    return allowed_moves

def find_robots(region):
    robots = []
    for i, row in enumerate(region):
        for j, cell in enumerate(row):
            if cell == "@":
                robots.append((i, j))
    return tuple(robots)


test_input = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

# print(handle_lake(test_input))
print(handle_lake_two(test_input))

with open("input.txt") as f:
    data = f.read()
    # print(handle_lake(data))
    print(handle_lake_two(data))
    #45408190464
