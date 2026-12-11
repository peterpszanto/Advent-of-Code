import os

pattern = ""
totallength = 0
totallength2 = 0
barcode = ""

def matchstrings(str1, str2):
    j = 0
    while True:
        for i in range (0, len(str1)):
            if(i+j*len(str1) >= len(str2)):
                return True
            if(str1[i] == "?" and str2[i+j*len(str1)] != "?"):
                str1 = list(str1)
                str1[i] = str2[i+j*len(str1)]
                str1 = "".join(str1)
            if(str2[i+j*len(str1)] != "?" and str1[i] != str2[i+j*len(str1)]):
                return False
        j += 1

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'input.txt')
with open(file_path, "r") as f:
    for line in f:
        barcode += line.strip("\n")
        line2 = line.strip("\n").rstrip("?")
        patternidx = 1
        pattern = line2[:patternidx]

        if(len(pattern)):
            while(not matchstrings(pattern, line2)):
                patternidx += 1
                pattern = line2[:patternidx]
            totallength += len(pattern)
        else:
            totallength += 1
        pattern = ""


patternidx = 1
pattern = barcode[:patternidx]

if(len(pattern)):
    while(not matchstrings(pattern, barcode)):
        patternidx += 1
        pattern = barcode[:patternidx]
    totallength2 += len(pattern)
else:
    totallength2 += 1

print(totallength)
print(totallength2)
