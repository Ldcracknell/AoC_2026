with open("input.txt") as f:
    input = list(f.read())

#input = list("roygbv")

waypoints = ["r", "o", "y", "g", "b", "v"]

distance = 0
current_pos = "x"
target_pos = ""

marker = 0

for i in input:
    print(i)
    target_pos = i
    while target_pos != current_pos:
        distance += 1
        marker += 1
        if marker > 5:
            marker = 0
        current_pos = waypoints[marker]
    print(distance)
    current_pos = "x"

print(distance)