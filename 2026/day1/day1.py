import os

ids = {}
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    for line in f:
        if(int(line) not in ids):
            ids[int(line)] = 1
        else:
            ids[int(line)] += 1

sorted_desc = sorted(ids, key=ids.get, reverse=True)
sorted_asc = sorted(ids, key=ids.get)
print(sorted_desc[0]*sorted_desc[1]*sorted_desc[2])
print(sorted_asc[0]*sorted_asc[1]*sorted_asc[2])

