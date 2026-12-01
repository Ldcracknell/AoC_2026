file = open("input.txt", "r")

ids = []

for line in file:
    ids.append(line.strip())

my_dict = {}

for item in ids:
    if item in my_dict:
        my_dict[item]["count"] += 1
    else:
        my_dict[item] = {"id": id, "count": 1}

sorted_dict = dict(sorted(my_dict.items(), key=lambda x: x[1]["count"], reverse=True))

top_3 = []

for key, value in list(sorted_dict.items())[:3]:
    print(key, value)
    top_3.append(int(key))

print(top_3[0] * top_3[1] * top_3[2])