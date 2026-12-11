import os

matrix = []
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input2.txt')
with open(file_path, "r") as f:
    for line in f:
        matrix.append(list(line.strip("\n")))

matrix[0][0] = "F"
matrix[0][len(matrix[0])-1] = "7"
matrix[len(matrix)-1][len(matrix[0])-1] = "J"
matrix[len(matrix)-1][0] = "L"

def deduceTrace(y, x):
    leftCon = "u"
    rightCon = "u"
    upCon = "u"
    downCon = "u"
    leftObst = False
    rightObst = False
    upObst = False
    downObst = False
    if x != 0:
        left = matrix[y][x-1]
        if left != ".":
            leftCon = "f"
        if left == "F" or left == "L" or left == "-":
            leftCon = "t"
            leftObst = False
        elif left == "#":
            leftObst = True
    else:
        leftObst = True
        leftCon = "f"
    if x < len(matrix[y])-1:
        right = matrix[y][x+1]
        if right != ".":
            rightCon = "f"
        if right == "7" or right == "J" or right == "-":
            rightCon = "t"
            rightObst = False
        elif right == "#":
            rightObst = True
    else:
        rightObst = True
        rightCon = "f"
    if y != 0:
        up = matrix[y-1][x]
        if up != ".":
            upCon = "f"
        if up == "F" or up == "7" or up == "|":
            upCon = "t"
            upObst = False
        elif up == "#":
            upObst = True
    else:
        upObst = True
        upCon = "f"
    if y < len(matrix)-1:
        down = matrix[y+1][x]
        if down != ".":
            downCon = "f"
        if down == "L" or down == "J" or down == "|":
            downCon = "t"
            downObst = False
        elif down == "#":
            downObst = True
    else:
        downObst = True
        downCon = "f"
    
    if leftCon == "t" and rightCon == "t":
        return "-"
    if leftCon == "t" and upCon == "t":
        return "J"
    if leftCon == "t" and downCon == "t":
        return "7"
    if rightCon == "t" and upCon == "t":
        return "L"
    if rightCon == "t" and downCon == "t":
        return "F"
    if upCon == "t" and downCon == "t":
        return "|"
    
    if (rightCon == "f" or rightObst) and (upObst or upCon == "f"):
        return "7"
    if (rightCon == "f" or rightObst) and (downObst or downCon == "f"):
        return "J"   
    if (leftCon == "f" or leftObst) and (upObst or upCon == "f"):
        return "F"
    if (leftCon == "f" or leftObst) and (downObst or downCon == "f"):
        return "L" 
    if (upCon == "f" or upObst) and (downObst or downCon == "f"):
        return "-"    
    if (leftCon == "f" or leftObst) and (rightObst or rightCon == "f"):
        return "|"

    return "."

totalTime = 0
values = {"#": 0, ".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

changed = True

while changed:
    changed = False
    for y in range(0, len(matrix)):
        for x in range(0, len(matrix[y])):
            if matrix[y][x] == ".":
                matrix[y][x] = deduceTrace(y, x)
                if(matrix[y][x] != "."):
                    changed = True
             

for y in range(0, len(matrix)):
    for x in range(0, len(matrix[y])):
        totalTime += values[matrix[y][x]] * (1 + y + (x * 1000))

for i in range(0, len(matrix)):
    print(''.join(matrix[i]))
print(totalTime)
