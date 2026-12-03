import timer


# red, orange, yellow, green, blue, violet
# roygbv
# gr
# 3 - 1 = 2

# def calculate_distance(col, next_col):

def part1(): 
    f = open("02-input.txt")
    path = list(f.read())

    pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b':4 , 'v':5 }
    dist = 0

    for i, next_col in enumerate(path):
        if i == 0: 
            col = 'r'
        else: col = path[i - 1]
        next_col = path[i]


        order = pattern[col]
        next_order = pattern[next_col]

        if (next_order == order):
            dist += len(pattern)

        elif (next_order < order):
            spots_to_end = 0
            if col == 'v': 
                spots_to_end = 1
            else:
                spots_to_end = len(pattern)  - order
            dist += spots_to_end + next_order

        else:
            dist += next_order - order
    return dist


print("Day 2\n---")
timer.BenchmarkTimer(part1, prefix_str="Part 1: ")
# timer.BenchmarkTimer(part1, prefix_str="Part 2: ")
