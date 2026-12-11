import os

seed = ""
start = 0
length = 0
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    i = 0
    for line in f:
        if(i == 0):
            seed = line.strip("\n").split(" ")[-1]
        if(i == 1):
            start = int(line.split(" ")[-1])
        if(i == 2):
            length = int(line.split(" ")[-1])
        i += 1

def algorithm(word, n):
    result = ""
    if n != 1:
        substring = word[n-1:n+n-1]
        result = word + substring[::-1]
        return result
    else:
        return word + word[0]

i = 1
while(len(seed) < start + length):
    seed = algorithm(seed, i)
    i += 1

print(seed[start-1:start-1+length])
