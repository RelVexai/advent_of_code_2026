#Part One

# Conditions:

# up_l = [r,c]
# up_r = [r, c+d]
# down_l = [r+d, c]
# down_r = [r+d, c+d]

# c + d < W and r + d < H

grid = []

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        grid.append(line)

H = len(grid)
W = len(grid[0])

square_count = 0


for r in range(H):
    for c in range(W):
        if grid[r][c] != "#":
            continue
        d = 1
        while c + d < W and r + d < H:
            if grid[r][c+d] == "#" and grid[r+d][c] == "#" and grid[r+d][c+d] == "#":
                square_count += 1
            d += 1


print(square_count)

# Part Two

#Conditions:

# up_l = [r,c]
# up_r = [r+dr, c+dc]
# down_l = [r+dc, c-dr]
# down_r = [r+dr+dc, c+dc-dr]

# r + dr +dc < H and c + dc < W and c - dr >= 0

square_count_2 = 0

for r in range(H):
    for c in range(W):
        if grid[r][c] != "#":
            continue 
        dr = 0
        while r + dr + 1 < H and dr <= c:
            dc = 1
            while r + dr +dc < H and c + dc < W:
                if grid[r+dr][c+dc] == "#" and grid[r+dc][c-dr] == "#" and grid[r+dr+dc][c+dc-dr] == "#":
                    square_count_2 += 1
                dc += 1
            dr += 1

print(square_count_2)