import timer

# red, orange, yellow, green, blue, violet
# roygbv
# gr
# 3 - 1 = 2
pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b':4 , 'v':5 }

def calculate_distance(col, next_col):
    order = pattern[col]
    next_order = pattern[next_col]

    if (next_order == order):
        return len(pattern)

    elif (next_order < order):
        spots_to_end = 0
        if col == 'v': 
            spots_to_end = 1
        else:
            spots_to_end = len(pattern)  - order
        return spots_to_end + next_order

    else:
        return next_order - order

def calculate_total_distance(path): 
    dist = 0
    for i, next_col in enumerate(path):
        if i == 0: 
            col = 'r'
        else: col = path[i - 1]
        next_col = path[i]

        dist += calculate_distance(col, next_col)

    return dist

def part1(): 
    f = open("02-input.txt")
    path = list(f.read())
    return calculate_total_distance(path)

def part2():
    f = open("02-input.txt")
    rev_path = ['r', 'v', 'b', 'g', 'y', 'o']
    path = list(f.read())
    new_path = list()

    for col in rev_path: 
        for node in path:
            if node == col:
                new_path.append(node)

    return calculate_total_distance(new_path)
    

print("Day 2\n---")
timer.BenchmarkTimer(part1, prefix_str="Part 1: ")
timer.BenchmarkTimer(part2, prefix_str="Part 2: ")
