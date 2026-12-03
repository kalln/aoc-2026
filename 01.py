from typing import Dict

# todo split up into two parts and use the timer module to time it
def find_most_common(d: Dict[str, int]) -> int:
    largest_container = None
    largest_container_count = None
    for key in d.keys():
        current_container_id = key
        current_container_count = d[key]
        if largest_container is None and largest_container_count is None:
            # empty
            count = d[key]
            
            largest_container = current_container_id 
            largest_container_count = current_container_count
        elif isinstance(largest_container_count, int) and largest_container_count > current_container_count:
            largest_container = current_container_id 
            largest_container_count = current_container_count
    
    # largest found, remove it
    if largest_container is not None:
        d.pop(largest_container) 
        return int(largest_container) 

    return -1 

f = open("01-input.txt")
input = f.read().split("\n")

count = {}

# go trough them all 
for container_id in input:
    value = count.get(container_id)
    if value is None:
        count[container_id] = 1
    else:
        count[container_id] += 1
    
# then get the three most popular

xs = []
for key in range(3):
    xs.append(find_most_common(count))

print(xs[0] * xs[1] * xs[2])
    
