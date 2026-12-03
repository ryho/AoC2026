

def count_squares(forest:str):
    square_count = 0
    forest = forest.splitlines()
    for i,row in enumerate(forest):
        for j,cell in enumerate(row):
            if cell != "#":
                continue
            max_size = min(len(row)-j-1,len(forest)-i-1)
            for size in range(1,max_size+1):
                if row[j+size]=="#" and forest[i+size][j+size]=="#" and forest[i+size][j]=="#":
                    square_count+=1
                size+=1
    return square_count

def count_squares_with_rotation(forest:str):
    square_count = 0
    forest = forest.splitlines()
    for i,row in enumerate(forest):
        for j,cell in enumerate(row):
            if cell != "#":
                continue
            max_rotation = min(j, len(forest)-i-2)
            for rotation in range(max_rotation+1):
                max_size = min(len(row)-j-1,len(forest)-i-rotation-1)
                for size in range(1,max_size+1):
                    if (forest[i+rotation][j+size]=="#" and
                            forest[i+size+rotation][j+size-rotation]=="#" and
                            forest[i+size][j-rotation]=="#"):
                        square_count+=1
    return square_count

testInput = """#.###
.##.#
##.##
.#.#.
.##.#
"""

print(testInput)
print(count_squares_with_rotation(testInput))


with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(count_squares_with_rotation(content))
