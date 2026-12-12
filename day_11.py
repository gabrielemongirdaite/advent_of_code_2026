import time
import re
import math
from collections import Counter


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


def run_instruction_part1(instruction, acc):
    for i in instruction:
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
    return acc


def run_instruction_part2_ranges(instruction, acc_range):
    tmp_acc = []
    if instruction[0] == "+ if >":
        if acc_range[0] > instruction[2]:
            tmp_acc.append(sorted([acc_range[0] + instruction[1], acc_range[-1] + instruction[1]]))
        elif acc_range[0] <= instruction[2] < acc_range[-1]:
            tmp_acc.append([acc_range[0], instruction[2]])
            tmp_acc.append(sorted([instruction[2] + 1 + instruction[1], acc_range[-1] + instruction[1]]))
        else:
            tmp_acc.append(acc_range)
    elif instruction[0] == "+ if <":
        if acc_range[-1] < instruction[2]:
            tmp_acc.append(sorted([acc_range[0] + instruction[1], acc_range[-1] + instruction[1]]))
        elif acc_range[0] < instruction[2] <= acc_range[-1]:
            tmp_acc.append([instruction[2], acc_range[-1]])
            tmp_acc.append(sorted([acc_range[0] + instruction[1], instruction[2] - 1 + instruction[1]]))
        else:
            tmp_acc.append(acc_range)
    elif instruction[0] == "- if <":
        if acc_range[-1] < instruction[2]:
            tmp_acc.append(sorted([instruction[1] - acc_range[0], instruction[1] - acc_range[-1]]))
        elif acc_range[0] < instruction[2] <= acc_range[-1]:
            tmp_acc.append(sorted([instruction[2], acc_range[-1]]))
            tmp_acc.append(sorted([instruction[1] - acc_range[0], instruction[1] - (instruction[2] - 1)]))
        else:
            tmp_acc.append(acc_range)
    elif instruction[0] == "- if >":
        if acc_range[0] > instruction[2]:
            tmp_acc.append(sorted([instruction[1] - acc_range[0], instruction[1] - acc_range[-1]]))
        elif acc_range[0] <= instruction[2] < acc_range[-1]:
            tmp_acc.append([acc_range[0], instruction[2]])
            tmp_acc.append(sorted([instruction[1] - (instruction[2] + 1), instruction[1] - acc_range[-1]]))
        else:
            tmp_acc.append(acc_range)
    elif instruction[0] == "+":
        tmp_acc.append([acc_range[0] + instruction[1], acc_range[-1] + instruction[1]])
    else:
        tmp_acc.append(sorted([instruction[1] - acc_range[0], instruction[1] - acc_range[-1]]))
    return tmp_acc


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
g_original = g1.copy()
g1.reverse()
current_answer = [(-math.inf, math.inf)]
cg = Counter(current_answer)

for ind, i in enumerate(g_original):
    tmp_dct = {}
    for j in cg:
        tmp = []
        tmp.extend(run_instruction_part2_ranges(i, j))
        for k in tmp:
            if (k[0], k[1]) not in tmp_dct:
                tmp_dct[(k[0], k[1])] = cg[j]
            else:
                tmp_dct[(k[0], k[1])] += cg[j]
    tmp_dct = Counter(tmp_dct)
    cg = tmp_dct

answer = 0
for i in cg:
    if i[0] <= 2026.0 <= i[1]:
        answer += cg[i]

print('2nd part answer: ' + str(answer))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
