import os

dial = 50
passwd = 0
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    for line in f:
        if(line[0] == "R"):
            dial += int(line[1:])
        else:
            dial -= int(line[1:])
        while(dial >= 100):
            dial -= 100
        while(dial < 0):
            dial += 100
        if(dial == 0):
            passwd += 1
        print(dial)

print(passwd)
        