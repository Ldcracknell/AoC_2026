with open("input.txt") as f:
    input = list(f.read())

#input = list("vbgyor")

waypoints = ["r", "o", "y", "g", "b", "v"]

def get_distance(current, letter):
    distance = 0
    current_pos = "x"
    target_pos = letter

    marker = waypoints.index(current)

    while target_pos != current_pos:
        distance += 1
        marker += 1
        if marker > 5:
            marker = 0
        current_pos = waypoints[marker]
    current_pos = "x"

    return(distance)

sorted = ""
start = "r"
best_distance = -1
best_colour = "x"

for i in range(6):
    for colour in waypoints:
        if input.count(colour) > 0:
            dist = get_distance(start, colour)
            if dist > best_distance:
                best_distance = dist
                best_colour = colour

    sorted += best_colour * input.count(best_colour)
    input = [x for x in input if x != best_colour]
    start = best_colour
    best_distance = -1
    best_colour = "x"

print(sorted)

distance = 0
current_pos = "x"
target_pos = ""

marker = 0

for i in sorted:
    target_pos = i
    while target_pos != current_pos:
        distance += 1
        marker += 1
        if marker > 5:
            marker = 0
        current_pos = waypoints[marker]
    current_pos = "x"

print(distance)