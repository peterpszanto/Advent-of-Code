import os
import math

instructions = {}
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    for line in f:
        if(line.split(" ")[0] not in instructions):
            instructions[line.split(" ")[0]] = [line.replace(" is ", "").strip("\n")[len(line.split(" ")[0]):]]
        else:
            instructions[line.split(" ")[0]].append(line.replace(" is ", "").strip("\n")[len(line.split(" ")[0]):])

queue = ["SHOVEL"]
knownCoords = {}
checked = []

def handleInstruction(instruction):
    if(instruction not in checked):
        checked.append(instruction)
    else:
        return
    for i in range (0, len(instructions[instruction])):
        if(instructions[instruction][i].split(" ")[0]) == "between":
            if instructions[instruction][i].split(" ")[1] not in knownCoords:
                if instructions[instruction][i].split(" ")[1] not in queue:
                    queue.append(instructions[instruction][i].split(" ")[1])
                if instruction not in queue:
                    queue.append(instruction)
            if instructions[instruction][i].split(" ")[3] not in knownCoords:
                if instructions[instruction][i].split(" ")[3] not in queue:
                    queue.append(instructions[instruction][i].split(" ")[3])
                if(instruction not in queue):
                    queue.append(instruction)
            elif (instructions[instruction][i].split(" ")[1] in knownCoords and instructions[instruction][i].split(" ")[3] in knownCoords):
                x1 = knownCoords[instructions[instruction][i].split(" ")[1]].split(",")[0]
                y1 = knownCoords[instructions[instruction][i].split(" ")[1]].split(",")[1]
                x2 = knownCoords[instructions[instruction][i].split(" ")[3]].split(",")[0]
                y2 = knownCoords[instructions[instruction][i].split(" ")[3]].split(",")[1]
                knownCoords[instruction] = str(math.floor((int(x1)+int(x2))/2)) + "," + str(math.floor((int(y1)+int(y2))/2))
        elif(instructions[instruction][i].split(" ")[0]) == "at":
            knownCoords[instruction] = instructions[instruction][i].split(" ")[1]
        elif("from" in instructions[instruction][i]):
            if(instructions[instruction][i].split(" ")[-1] not in knownCoords):
                if instructions[instruction][i].split(" ")[-1] not in queue:
                    queue.append(instructions[instruction][i].split(" ")[-1])
            else:
                x1 = int(knownCoords[instructions[instruction][i].split(" ")[-1]].split(",")[0])
                y1 = int(knownCoords[instructions[instruction][i].split(" ")[-1]].split(",")[1])
                x2 = int(instructions[instruction][i].split(" ")[0].split(",")[0])
                y2 = int(instructions[instruction][i].split(" ")[0].split(",")[1])
                knownCoords[instruction] = str(x1 + x2) + "," + str(y1 + y2)
        else:
            if instructions[instruction][i].split(" ")[1] not in knownCoords:
                if instructions[instruction][i].split(" ")[1] not in queue:
                    queue.append(instructions[instruction][i].split(" ")[1])
                if instruction not in queue:
                    queue.append(instruction)
            if instructions[instruction][i].split(" ")[3] not in knownCoords:
                if instructions[instruction][i].split(" ")[3] not in queue:
                    queue.append(instructions[instruction][i].split(" ")[3])
                if(instruction not in queue):
                    queue.append(instruction)
            elif (instructions[instruction][i].split(" ")[1] in knownCoords and instructions[instruction][i].split(" ")[3] in knownCoords):
                x1 = knownCoords[instructions[instruction][i].split(" ")[1]].split(",")[0]
                y1 = knownCoords[instructions[instruction][i].split(" ")[1]].split(",")[1]
                x2 = knownCoords[instructions[instruction][i].split(" ")[3]].split(",")[0]
                y2 = knownCoords[instructions[instruction][i].split(" ")[3]].split(",")[1]
                print(x1 + "," + y1 + " - " + x2 + "," + y2)
                knownCoords[instruction] = str(math.floor((int(x1)+int(x2))/2)) + "," + str(math.floor((int(y1)+int(y2))/2))

def addExtra(current):
    for key, value in instructions.items():
        found = False
        for i in range (0, len(value)):
            if ((" " + current) in value[i]):
                if "from" in value[i]:
                    x = str(int(value[i].split(" from ")[0].split(",")[0])*(-1))
                    y = str(int(value[i].split(" from ")[0].split(",")[1])*(-1))
                    if current not in instructions:
                        instructions[current] = [x+","+y+" from "+key]
                    else:
                        instructions[current].append(x+","+y+" from "+key)
                    queue.append(current)
                    found = True
                    break
                else:
                    if current not in instructions:
                        instructions[current] = ["outside " + key + " and " + value[i].replace(current, "").strip("between ").strip(" and ")]
                    else:
                        instructions[current].append("outside " + key + " and " + value[i].replace(current, "").strip("between ").strip(" and "))
                    queue.append(current)
                    found = True
                    break
        if found:
            break

while queue:
    current = queue.pop(0)
    if(current not in instructions):
        addExtra(current)
    else:
        handleInstruction(current)
    if not queue and checked:
        print(queue)
        print(checked)

#print(checked)
print(knownCoords["SHOVEL"])




