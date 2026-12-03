# Part one

colors = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

from pathlib import Path

way = (Path(__file__).parent / "day2.txt").read_text().strip()
current = 0
step_sum = 0

for i in range(len(way)):
    if colors[way[i]] > current:
        sums = colors[way[i]] - current
        step_sum += sums
        current = colors[way[i]]
    elif colors[way[i]] <= current:
        sums = (6 - current) + colors[way[i]]
        step_sum += sums
        current = colors[way[i]]

print(step_sum)



# Part two
current_2 = 0
step_sum_2 = 0
box = list(way)

while len(box) > 0:
    max_dist = -1 
    best_char = None   
    for cand in set(box):
        target = colors[cand]
        if target > current_2:
            dist = target - current_2
        else:
            dist = (6 - current_2) + target
        if dist > max_dist:
            max_dist = dist
            best_char = cand

    step_sum_2 += max_dist
    current_2 = colors[best_char]
    box.remove(best_char)

print(step_sum_2)

