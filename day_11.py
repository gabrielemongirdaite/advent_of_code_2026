import time
import re


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    ids = []
    for i in lines:
        n = re.findall(r'-?\d+(?:\.\d+)?', i)
        if "if" in i and "+" in i and ">" in i:
            ids.append(["+ if >", int(n[0]), int(n[1])])
        elif "if" in i and "+" in i and "<" in i:
            ids.append(["+ if <", int(n[0]), int(n[1])])
        elif "if" in i and "<" in i:
            ids.append(["- if <", int(n[0]), int(n[1])])
        elif "if" in i and ">" in i:
            ids.append(["- if >", int(n[0]), int(n[1])])
        elif "+" in i:
            ids.append(["+", int(n[0])])
        else:
            ids.append(["-", int(n[0])])
    return ids


start_time = time.time()
g1 = read_file('input_day11.txt')
acc = 2026
for i in g1:
    if i[0] == "+ if >":
        acc += i[1] if acc > i[2] else 0
    elif i[0] == "+ if <":
        acc += i[1] if acc < i[2] else 0
    elif i[0] == "- if <":
        acc = i[1] - acc if acc < i[2] else acc
    elif i[0] == "- if >":
        acc = i[1] - acc if acc > i[2] else acc
    elif i[0] == "+":
        acc += i[1]
    else:
        acc = i[1] - acc
print('1st part answer: ' + str(acc))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
print('2nd part answer: ' + str())
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
