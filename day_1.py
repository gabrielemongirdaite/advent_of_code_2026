import time
from collections import Counter


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    ids = []
    for i in lines:
        ids.append(int(i))
    return ids


start_time = time.time()
g1 = read_file('input_day1.txt')
cg = Counter(g1)
ind = 0
result1 = 1
result2 = 1
for i in cg.most_common():
    if ind <= 2:
        result1 *= i[0]
    elif ind >= len(cg) - 3:
        result2 *= i[0]
    ind += 1
print('1st part answer: ' + str(result1))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
print('2nd part answer: ' + str(result2))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
