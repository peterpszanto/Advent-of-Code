import os

matrix = []
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    for line in f:
        matrix.append(line.strip("\n"))

squares = 0
squares2 = 0
for i in range (0, len(matrix)):
    for j in range (0, len(matrix[i])):
        if(matrix[i][j] == "#"):
            for k in range (j+1, len(matrix[i])):
                if(i+k-j < len(matrix)):
                    if(matrix[i][k] == "#" and matrix[i+k-j][j] == "#" and matrix[i+k-j][k] == "#"):
                        squares += 1
            for l in range (i, len(matrix)):
                for k in range (j+1, len(matrix[i])):
                    if(i+k-j < len(matrix) and k-j+l < len(matrix) and j+i-l < len(matrix[i+k-j]) and j+i-l >= 0 and i-l+k < len(matrix[k-j+l]) and i-l+k >= 0):
                        if(matrix[l][k] == "#" and matrix[i+k-j][j+i-l] == "#" and matrix[k-j+l][i-l+k] == "#"):
                            squares2 += 1            

print(squares)
print(squares2)

