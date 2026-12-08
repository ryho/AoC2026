
def process_coordinates_advanced(lines, target,coordinates):
    # this is just a copy of the normal one and does not yet work
    all_keys = list(coordinates.keys())
    while lines:
        new_lines = []
        for line in lines:
            name = None
            coordinate = None
            if "from" in line:
                # B is +17,-161 from A
                parts = line.split(" is ")
                name = parts[0]
                all_keys.append(name)
                parts = parts[1].split(" from ")
                parent = parts[1]
                all_keys.append(parent)
                # print(f"parent: {parent}, name: {name}, coordinate: {coordinate}, coordinates: {coordinates}")
                if parent in coordinates:
                    parts = parts[0].split(",")
                    coordinate = [int(parts[0]),int(parts[1])]
                    parent_location = coordinates[parent]
                    coordinate[0] += parent_location[0]
                    coordinate[1] += parent_location[1]
                    coordinates[name] = coordinate
                elif name in coordinates:
                    parts = parts[0].split(",")
                    coordinate = [int(parts[0]),int(parts[1])]
                    parent_location = coordinates[name]
                    coordinate[0] -= parent_location[0]
                    coordinate[1] -= parent_location[1]
                    coordinates[parent] = coordinate
                    name = parent
                else:
                    new_lines.append(line)
            elif "between" in line:
                # D is between E and B
                parts = line.split(" is between ")
                name = parts[0]
                parts = parts[1].split(" and ")
                first = parts[0]
                second = parts[1]
                if first in coordinates and second in coordinates:
                    first_coord = coordinates[first]
                    second_coord = coordinates[second]
                    x = int((first_coord[0]+second_coord[0])/2)
                    y = int((first_coord[1]+second_coord[1])/2)
                    coordinate = [x,y]
                    coordinates[name] = coordinate
                elif name in coordinates and (first in coordinates or second in coordinates):
                    if first in coordinates:
                        neighbor_coord = coordinates[first]
                        missing = second
                    else:
                        neighbor_coord = coordinates[second]
                        missing = first
                    name_coord = coordinates[name]
                    # x = (A+B)/2
                    # 2x = a+b
                    # 2x-b = a
                    x = name_coord[0]*2-neighbor_coord[0]
                    y = name_coord[1]*2-neighbor_coord[1]
                    coordinate = [x,y]
                    coordinates[missing] = coordinate
                    name = missing
                else:
                    new_lines.append(line)
            if coordinate is not None:
                print(f"name: {name}, coordinate: {coordinate}")
            else:
                print(f"deferred line {line}")
            if name == target and coordinate is not None:
                return coordinate
        if len(new_lines) == len(lines):
            raise RuntimeError(f"Cannot find {target}, unable to make progress")
        print(f"processed {len(lines)} inputs, deferred {len(new_lines)}")
        lines = new_lines
    raise RuntimeError(f"Cannot find {target}, finished list and did not find {target}")

def process_coordinates(lines, target):
    lines = lines.splitlines()
    coordinates = {}
    while lines:
        new_lines = []
        for line in lines:
            name = None
            coordinate = None
            if "is at" in line:
                parts = line.split(" is at ")
                name = parts[0]
                parts = parts[1].split(",")
                coordinate = [int(parts[0]),int(parts[1])]
                coordinates[name] = coordinate
            elif "from" in line:
                parts = line.split(" is ")
                name = parts[0]
                parts = parts[1].split(" from ")
                parent = parts[1]
                # print(f"parent: {parent}, name: {name}, coordinate: {coordinate}, coordinates: {coordinates}")
                if parent in coordinates:
                    parts = parts[0].split(",")
                    coordinate = [int(parts[0]),int(parts[1])]
                    parent_location = coordinates[parent]
                    coordinate[0] += parent_location[0]
                    coordinate[1] += parent_location[1]
                    coordinates[name] = coordinate
                elif name in coordinates:
                    parts = parts[0].split(",")
                    coordinate = [int(parts[0]),int(parts[1])]
                    parent_location = coordinates[name]
                    coordinate[0] -= parent_location[0]
                    coordinate[1] -= parent_location[1]
                    coordinates[parent] = coordinate
                    name = parent
                else:
                    new_lines.append(line)
            elif "between" in line:
                parts = line.split(" is between ")
                name = parts[0]
                parts = parts[1].split(" and ")
                first = parts[0]
                second = parts[1]
                if first in coordinates and second in coordinates:
                    first_coord = coordinates[first]
                    second_coord = coordinates[second]
                    x = int((first_coord[0]+second_coord[0])/2)
                    y = int((first_coord[1]+second_coord[1])/2)
                    coordinate = [x,y]
                    coordinates[name] = coordinate
                elif name in coordinates and (first in coordinates or second in coordinates):
                    if first in coordinates:
                        neighbor_coord = coordinates[first]
                        missing = second
                    else:
                        neighbor_coord = coordinates[second]
                        missing = first
                    name_coord = coordinates[name]
                    # x = (A+B)/2
                    # 2x = a+b
                    # 2x-b = a
                    x = name_coord[0]*2-neighbor_coord[0]
                    y = name_coord[1]*2-neighbor_coord[1]
                    coordinate = [x,y]
                    coordinates[missing] = coordinate
                    name = missing
                else:
                    new_lines.append(line)
            if coordinate is not None:
                print(f"name: {name}, coordinate: {coordinate}")
            else:
                print(f"deferred line {line}")
            if name == target and coordinate is not None:
                return coordinate
        if len(new_lines) == len(lines):
            return process_coordinates_advanced(new_lines, target, coordinates)
        print(f"processed {len(lines)} inputs, deferred {len(new_lines)}")
        lines = new_lines
    raise RuntimeError(f"Cannot find {target}, finished list and did not find {target}")






test_input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

print(process_coordinates(test_input, "SHOVEL"))


with open("input.txt") as f:
    content = f.read()
    print(process_coordinates(content, "SHOVEL"))
    print(process_coordinates(content, "X"))
