import time
from itertools import combinations
from operator import itemgetter


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    ids = []
    for y, i in enumerate(lines):
        for x, j in enumerate(i):
            if j == '#':
                ids.append((x, y))
    return ids


def trees_to_right(trees, tree, tree_ind):
    tmp = []
    for j in trees[tree_ind + 1:]:
        if j[1] != tree[1]:
            break
        else:
            tmp.append(j)
    return tmp


start_time = time.time()
trees = read_file('input_day3.txt')
squares = 0
for ind, i in enumerate(trees):
    trees_to_the_right = trees_to_right(trees, i, ind)
    for j in trees_to_the_right:
        distance = j[0] - i[0]
        if (j[0], j[1] + distance) in trees and (i[0], i[1] + distance) in trees:
            squares += 1

print('1st part answer: ' + str(squares))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
squares2 = 0  # []
valid_comb = [i for i in list(combinations(trees, 2)) if i[0][0] < i[1][0] and i[0][1] <= i[1][1]]
for i in valid_comb:
    t1 = i[0]
    t2 = i[1]
    distance_x = t1[0] - t2[0]
    distance_y = t1[1] - t2[1]
    if (t2[0] + distance_y, t2[1] - distance_x) in trees and (t1[0] + distance_y, t1[1] - distance_x) in trees:
        # l = [[t1[0], t1[1]], [t2[0], t2[1]], [t2[0] + distance_y, t2[1] - distance_x],
        #      [t1[0] + distance_y, t1[1] - distance_x]]
        # l.sort(key=itemgetter(1))
        # l.sort(key=itemgetter(0), reverse=True)
        # if l not in squares2:
        #     squares2.append(l)
        squares2 += 1

print('2nd part answer: ' + str(squares2))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
