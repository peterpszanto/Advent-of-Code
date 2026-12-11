import os

acc = 2026

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    for line in f:
        line = line.strip('\n').replace("acc = ","").split(" ")
        if "if" in line:
            if line[-2] == ">":
                if acc > int(line[-1]):
                    if line[0] == "acc":
                        acc += int(line[2])
                    else:
                        acc = int(line[0]) - acc
            else:
                if acc < int(line[-1]):
                    if line[0] == "acc":
                        acc += int(line[2])
                    else:
                        acc = int(line[0]) - acc
        else:
            if line[0] == "acc":
                acc += int(line[2])
            else:
                acc = int(line[0]) - acc

print(acc)
        
