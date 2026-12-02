import time
from itertools import permutations
from collections import Counter


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read()
    instructions = []
    for i in lines:
        instructions.append(i)
    return instructions


def calculate_distances():
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    all_pairs = list(permutations(pattern, 2))
    dct = {}
    for i in all_pairs:
        ind1, ind2 = pattern.index(i[0]), pattern.index(i[1])
        if ind2 > ind1:
            dct[i] = ind2 - ind1
        else:
            dct[i] = ind2 - ind1 + 6
    for i in pattern:
        dct[(i, i)] = 6
    return dct


start_time = time.time()
g1 = read_file('input_day2.txt')
distances = calculate_distances()
result = 0
i1 = 'r'
for i in g1:
    i2 = i
    result += distances[(i1, i2)]
    i1 = i2

print('1st part answer: ' + str(result))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
cg = Counter(g1)
result2 = cg['r'] * 6 + 5 + (cg['v'] - 1) * 6 + 4 + (cg['g'] - 1) * 6 + 5 + (cg['y'] - 1) * 6 + 5 + (
            cg['o'] - 1) * 6

print('2nd part answer: ' + str(result2))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
