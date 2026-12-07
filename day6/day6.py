import math

# gets an unplaced neighbor of a number that has not yet been placed.
# who has the desired number of neighbors
def get_connection(connections, neighbor, count, placed):
    for num in connections[neighbor]:
        if len(connections[num]) == count and num not in placed:
            return num
    raise RuntimeError("could not find neighbor")

def get_connection_two(connections, neighbor1,neighbor2, count, placed):
    print(f"looking for neighbor neighbor1 {neighbor1}, neighbor2 {neighbor2}, count {count}")
    for num in connections[neighbor1] & connections[neighbor2]:
        if len(connections[num]) == count and num not in placed:
            return num
    raise RuntimeError(f"could not find neighbor neighbor1 {neighbor1}, neighbor2 {neighbor2}, count {count}, n1 cons {connections[neighbor1]}, n2 cons {connections[neighbor2]}, placed {placed}")


def create_grid(input, half):
    lines = input.splitlines()
    connections = {}
    for line in lines:
        parts = line.split("-")
        first_num = int(parts[0])
        other_nums = [int(subPart) for subPart in parts[1].split(",")]
        if first_num not in connections:
            connections[first_num] = set(other_nums)
        else:
            connections[first_num].update(other_nums)

        for otherNum in other_nums:
            if otherNum not in connections:
                connections[otherNum] = {first_num}
            else:
                connections[otherNum].add(first_num)
    print(f"connections: {connections}")

    side_length = math.isqrt(len(connections))

    corner_value = 0
    for key in connections:
        if len(connections[key]) == 2:
            corner_value = key
            break

    if half:
        length_to_run = int(side_length//2)+1
    else:
        length_to_run = side_length
    grid = [[0 for _ in range(length_to_run)] for _ in range(length_to_run)]
    grid[0][0] = corner_value
    placed = {corner_value}
    for length in range(1, length_to_run):
        count_adjust = 0
        if not half and length == length_to_run-1:
            count_adjust = 1
        # place along top edge
        current_value = grid[0][length-1]
        current_value = get_connection(connections, current_value, 3-count_adjust, placed)
        grid[0][length] = current_value
        placed.add(current_value)
        last_top_value = current_value

        # place next along left edge
        current_value = grid[length-1][0]
        current_value = get_connection(connections, current_value, 3-count_adjust, placed)
        grid[length][0] = current_value
        placed.add(current_value)
        last_side_value = current_value

        # place the values going down and across
        for i in range(1, length):
            # print(f"i: {i}, length: {length}, current_value: {current_value}")
            other_neighbor = grid[i][length-1]
            last_top_value = get_connection_two(connections, last_top_value,other_neighbor, 4-count_adjust, placed)
            grid[i][length] = last_top_value
            placed.add(last_top_value)

            other_neighbor = grid[length-1][i]
            last_side_value = get_connection_two(connections, last_side_value,other_neighbor, 4-count_adjust, placed)
            grid[length][i] = last_side_value
            placed.add(last_side_value)

        # place the last value
        for num in connections[last_side_value] & connections[last_top_value]:
            if num not in placed:
                grid[length][length] = num
                placed.add(num)
                break
    for row in grid:
        print(row)

    print(f"len(connections) {len(connections)}, length_to_run {length_to_run}, corner value: {corner_value}")
    return grid, length_to_run

def find_center(input):
    grid,length = create_grid(input, True)
    return grid[length-1][length-1]

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
# What are the coordinates of the light with ID 2026
def find_index(input):
    grid, length = create_grid(input, False)
    found = 0
    for i,row in enumerate(grid):
        for j,num in enumerate(row):
            if num == 1:
                i1 = i
                j1 = j
                found +=1
                if found == 4:
                    break
            elif num == 2:
                i2 = i
                j2 = j
                found +=1
                if found == 4:
                    break
            elif num == 3:
                i3 = i
                j3 = j
                found +=1
                if found == 4:
                    break
            elif num == 2026:
                i2026 = i
                j2026 = j
                found +=1
                if found == 4:
                    break
        if found == 4:
            break
    if found != 4:
        raise RuntimeError("did not find nums in grid")
    print(f"i1 {i1}, j1 {j1}, i2026 {i2026}, j2026 {j2026},length {length}")

    for leftToRight in [True, False]:
        for upAndDown in [True, False]:
            for rotate in range(3):
                new_i1 = i1
                new_j1 = j1
                new_i2 = i2
                new_j2 = j2
                new_i3 = i3
                new_j3 = j3
                new_i = i2026
                new_j = j2026
                if leftToRight:
                    new_j = length-1-new_j
                    new_j1 = length-1-new_j1
                    new_j2 = length-1-new_j2
                    new_j3 = length-1-new_j3
                if upAndDown:
                    new_i = length-1-new_i
                    new_i1 = length-1-new_i1
                    new_i2 = length-1-new_i2
                    new_i3 = length-1-new_i3
                for r in range(rotate):
                    old_i = new_i
                    old_i1 = new_i1
                    old_i2 = new_i2
                    old_i3 = new_i3
                    new_i = length-1-new_j
                    new_i1 = length-1-new_j1
                    new_i2 = length-1-new_j2
                    new_i3 = length-1-new_j3
                    new_j = old_i
                    new_j1 = old_i1
                    new_j2 = old_i2
                    new_j3 = old_i3
                #29,59, 47,30, 56,35
                if new_i1 - 47 == new_i2-29 == new_i3-56 and new_j1- 30 == new_j2-59 == new_j3-35:
                    return f"{new_i+47-new_i1},{new_j+59-new_j2}"
    raise RuntimeError("did not coordinate match")

example_input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

print(find_center(example_input))

with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(find_center(content))
    print(find_index(content))