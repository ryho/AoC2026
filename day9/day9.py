import copy
import sys

def simple_corrections(grid):
    changed = True
    while changed:
        changed = False
        for x,line in enumerate(grid):
            for y,c in enumerate(line):
                if c != '.':
                    continue
                i = [x,y]
                lookup = str(get_top(grid,i)+get_left(grid,i)+get_right(grid,i)+get_down(grid,i))
                if (lookup.count('N') == 2 and  lookup.count('M') > 0 and
                        lookup.count('M')+lookup.count('Y') == 2):
                    lookup = lookup.replace('M','Y')
                if lookup.count('Y') == 2 and  lookup.count('M') > 0:
                    lookup = lookup.replace('M','N')

                if lookup in desired_shape:
                    grid[x][y] = desired_shape[lookup]
                    changed = True

def correct_circuit_board(data):
    grid = create_grid(data)

    simple_corrections(grid)

    print_grid(grid)

    return calc_print_time(grid)

def correct_circuit_board_two(data):
    grid = create_grid(data)

    print("Start:")
    print_grid(grid)

    simple_corrections(grid)

    print("Simple:")
    print_grid(grid)

    grid, success = advanced_circuit_board_iterative(grid)
    if not success:
        raise ValueError("unable to correct circuit board")

    print("Advanced:")
    print_grid(grid)

    return calc_print_time(grid)

def advanced_circuit_board_iterative(grid):
    # find next spot to update
    start_i, done = next_index(grid, [0,0])
    if done:
        # started with finished grid
        return grid, True
    # figure out all possible pieces
    start_options, start_run_loop_check, start_failed = get_options(grid,start_i)
    if start_failed:
        return None, False
    queue = [{
        "i": start_i,
        "options": start_options,
        "run_loop_check": start_run_loop_check,
    }]

    while len(queue) > 0:
        curr = queue[len(queue)-1]
        if len(curr["options"]) == 0:
            grid[curr["i"][0]][curr["i"][1]] = '.'
            queue.pop()
            continue
        grid[curr["i"][0]][curr["i"][1]] = curr["options"][len(curr["options"])-1]
        curr["options"] = curr["options"][:-1]

        if curr["run_loop_check"] and has_loop(grid, curr["i"]):
            _, done = next_index(grid, curr["i"])
            if done:
                return grid, True
            else:
                grid[curr["i"][0]][curr["i"][1]] = '.'
                continue
        # find next spot to update
        next_i, done = next_index(grid, curr["i"])
        if done:
            return grid, True
        # figure out all possible pieces
        next_options, next_run_loop_check, failed = get_options(grid,next_i)
        if failed:
            continue
        queue.append({
            "i": next_i,
            "options": next_options,
            "run_loop_check": next_run_loop_check,
        })
    return None, False

# This works but is very slow, and you need to set the following line for my input
# sys.setrecursionlimit(14000)
def advanced_circuit_board_recursive(grid, current,i):
    # find next spot to update
    i, done = next_index(current, i)
    if done:
        return current, True
    # figure out all possible pieces
    options, run_loop_check, failed = get_options(current,i)
    if failed:
        return None, False

    for option in options:
        current[i[0]][i[1]] = option
        if run_loop_check and has_loop(current, i):
            _, done = next_index(current, i)
            if done:
                return current, True
            else:
                current[i[0]][i[1]] = '.'
                return None, False

        result, done = advanced_circuit_board_recursive(grid, current,i)
        if done:
            return result, True
    # If none of the options work out, revert value and return
    current[i[0]][i[1]] = '.'
    return None, False

def get_options(current,i):
    lookup = str(get_top(current,i)+get_left(current,i)+get_right(current,i)+get_down(current,i))
    options = []
    run_loop_check = False
    if lookup.count('Y') > 2:
        # This is not a valid graph
        return None, False, True
    elif lookup.count('Y') == 2:
        # If two places can connect to the current one, then they must be connected.
        if lookup.count('M')>0:
            lookup = lookup.replace('M','N')
        options.append(desired_shape[lookup])
        run_loop_check = True
    elif lookup.count('Y')==1:
        for x,c in enumerate(lookup):
            if c == 'M':
                new_lookup = lookup[:x] + "Y"+ lookup[x+1:]
                new_lookup = new_lookup.replace("M","N")
                options.append(desired_shape[new_lookup])
    elif lookup.count('Y')==0:
        if lookup.count('N')>2:
            # There have to be at least two possible options to place a piece
            return None, False, True
        if lookup.count('M')!=2:
            return None, False, True
        lookup = lookup.replace('M','Y')
        options.append(desired_shape[lookup])
    return options, run_loop_check, False

def has_loop(grid, i:list):
    c = grid[i[0]][i[1]]
    a,b = index_from_char(c,i)
    # just choose a direction to go
    next = a
    prev = i
    while True:
        c = grid[next[0]][next[1]]
        # If we hit an empty cell, there is no finished loop at all
        if c == ".":
            return False
        a,b = index_from_char(c,next)
        # As long as we are not still at the start, check that we have not hit i
        # if we hit i, we found a loop
        if prev != i and (a == i or b == i) :
            return True
        if b == prev:
            prev = next
            next = a
        elif a == prev:
            prev = next
            next = b
        else:
            raise ValueError("both points are not prev")

def index_from_char(c, i):
    if c == "J":
        return [i[0], i[1]-1],[i[0]-1, i[1]]
    if c == "L":
        return [i[0]-1, i[1]],[i[0], i[1]+1]
    if c == "|":
        return [i[0]-1, i[1]],[i[0]+1, i[1]]
    if c ==  "-":
        return [i[0], i[1]-1],[i[0], i[1]+1]
    if c == "7":
        return [i[0], i[1]-1],[i[0]+1, i[1]]
    if c == "F":
        return [i[0]+1, i[1]],[i[0], i[1]+1]
    raise ValueError(f"invalid character found - likely invalid loop: {c}")

def has_full_loop(grid):
    # TODO: implement this check. Not entirely sure it is necessary
    return True

def next_index(grid, i:list):
    while grid[i[0]][i[1]] != ".":
        i, done = next_index_helper(grid, i)
        if done:
            return None, True
    return i, False

def next_index_helper(grid, i):
    next_i = i.copy()
    next_i[1] += 1
    if next_i[1] == len(grid[0]):
        next_i[1] = 0
        next_i[0] += 1
        if next_i[0] == len(grid):
            return None, True
    return next_i, False

def create_grid(data):
    grid = []
    for line in data.splitlines():
        grid.append(list(line))
    return grid

def print_grid(grid):
    for row in grid:
        print(''.join(row))

# multiply the base print time by the tile's position factor.
# The position factor starts at 1; it goes up by 1 for each tile
# between this tile and the top edge of the board, and
# it goes up by 1000 for each tile between this tile and the left edge of the board.
def calc_print_time(grid):
    print_time = 0
    for x,line in enumerate(grid):
        for y,c in enumerate(line):
            print_time += char_time[c]*(1+x+y*1000)
    return print_time

def get_top(grid, index):
    if index[0] == 0:
        return "N"
    return top[grid[index[0]-1][index[1]]]

def get_left(grid, index):
    if index[1] == 0:
        return "N"
    return left[grid[index[0]][index[1]-1]]

def get_right(grid, index):
    if index[1] == len(grid[0])-1:
        return "N"
    return right[grid[index[0]][index[1]+1]]

def get_down(grid, index):
    if index[0] == len(grid)-1:
        return "N"
    return down[grid[index[0]+1][index[1]]]

# top, left, right, down
desired_shape = {
    "YYNN":"J",
    "YNYN":"L",
    "YNNY":"|",
    "NYYN":"-",
    "NYNY":"7",
    "NNYY":"F",
}
top = {
    "J":"N",
    "L":"N",
    "|":"Y",
    "-":"N",
    "7":"Y",
    "F":"Y",
    ".":"M",
    "#":"N",
}
left = {
    "J":"N",
    "L":"Y",
    "|":"N",
    "-":"Y",
    "7":"N",
    "F":"Y",
    ".":"M",
    "#":"N",
}
right = {
    "J":"Y",
    "L":"N",
    "|":"N",
    "-":"Y",
    "7":"Y",
    "F":"N",
    ".":"M",
    "#":"N",
}
down = {
    "J":"Y",
    "L":"Y",
    "|":"Y",
    "-":"N",
    "7":"N",
    "F":"N",
    ".":"M",
    "#":"N",
}
# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print.
char_time = {
    "J":13,
    "L":11,
    "|":2,
    "-":3,
    "7":7,
    "F":5,
    ".":0,
    "#":0,
}

test_input_1 = """...#..
......
F...F.
L..7..
......
...#..
"""

test_input_2 = """F-7
|#|
L-J
"""

test_input_3 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""


print(correct_circuit_board_two(test_input_1))
print(correct_circuit_board_two(test_input_2))
print(correct_circuit_board_two(test_input_3))

with open("input.txt") as f:
    data = f.read()
    print(correct_circuit_board_two(data))