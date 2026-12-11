import os

distance = 0
current = 'r'
pattern = "roygbv"
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
length=0
with open(file_path, "r") as f:
    while True:
        command = f.read(1)
        if command not in pattern:
            break
        if(pattern.index(command) - pattern.index(current) <= 0):
            distance += 6 - pattern.index(current) + pattern.index(command)
        else:
            distance += pattern.index(command) - pattern.index(current)
        current = command
        length += 1
print(distance)
print((length-5)*6+25) #part two: this only works if all the commands are present