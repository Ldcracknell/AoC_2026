with open("input.txt") as f:
    forest = list(f.read().splitlines())

for i in range(len(forest)):
    forest[i] = list(forest[i])


print(forest)

total_squares = 0
distance = 0

line = ""

# loop through every tile
for i in range(len(forest)): # row
    for j in range(len(forest)): # item in row
        distance = 0
        line += forest[i][j]
        # if a tree in tile
        if forest[i][j] == "#":
            # loop through each item in the same row until #
            for k in range(len(forest) - j - 1):
                distance += 1
                if forest[i][k + j + 1] == "#":
                    print("hit")
                    print("distance", distance)
                    #top right corner found, now check distance below both
                    if (i + distance) < len(forest):
                        if forest[i + distance][j] == "#" and forest[i + distance][k + j + 1] == "#":
                            total_squares += 1
                            print("BANG")
                else:
                    print("miss")
    print(line)
    line = ""

print(total_squares)