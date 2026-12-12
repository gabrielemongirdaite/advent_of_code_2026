import time


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    fs = []
    ls = []
    js = []
    sevens = []
    Is = []
    dashes = []
    obstruction = []
    empty = []
    for y, i in enumerate(lines):
        for x, j in enumerate(i):
            if j == 'F':
                fs.append((x, y))
            elif j == "L":
                ls.append((x, y))
            elif j == 'J':
                js.append((x, y))
            elif j == '7':
                sevens.append((x, y))
            elif j == '|':
                Is.append((x, y))
            elif j == '-':
                dashes.append((x, y))
            elif j == '#':
                obstruction.append((x, y))
            else:
                empty.append((x, y))
    return fs, ls, js, sevens, Is, dashes, obstruction, empty, len(lines), len(lines[0])


start_time = time.time()
fs, ls, js, sevens, Is, dashes, obstruction, empty, max_y, max_x = read_file('input_day9.txt')
cont = True
while cont:
    tmp_empty = []
    for i in empty:
        i_obstruction = []
        i_connect = []
        i_above = (i[0], i[1] - 1)
        i_down = (i[0], i[1] + 1)
        i_left = (i[0] - 1, i[1])
        i_right = (i[0] + 1, i[1])
        if i_above[1] < 0 or i_above in obstruction or i_above in dashes or i_above in js or i_above in ls:
            i_obstruction.append('up')
        if i_down[1] > max_y - 1 or i_down in obstruction or i_down in dashes or i_down in fs or i_down in sevens:
            i_obstruction.append('down')
        if i_left[0] < 0 or i_left in obstruction or i_left in Is or i_left in sevens or i_left in js:
            i_obstruction.append('left')
        if i_right[0] > max_x - 1 or i_right in obstruction or i_right in Is or i_right in fs or i_right in ls:
            i_obstruction.append('right')

        if i_above in sevens or i_above in fs or i_above in Is:
            i_connect.append('up')
        if i_down in ls or i_down in js or i_down in Is:
            i_connect.append('down')
        if i_left in fs or i_left in ls or i_left in dashes:
            i_connect.append('left')
        if i_right in sevens or i_right in js or i_right in dashes:
            i_connect.append('right')

        if 'left' in i_obstruction and 'up' in i_obstruction:
            fs.append(i)
        elif 'left' in i_obstruction and 'down' in i_obstruction:
            ls.append(i)
        elif 'right' in i_obstruction and 'up' in i_obstruction:
            sevens.append(i)
        elif 'right' in i_obstruction and 'down' in i_obstruction:
            js.append(i)
        elif 'right' in i_obstruction and 'left' in i_obstruction:
            Is.append(i)
        elif 'up' in i_obstruction and 'down' in i_obstruction:
            dashes.append(i)
        elif 'left' in i_connect and 'up' in i_connect:
            js.append(i)
        elif 'left' in i_connect and 'down' in i_connect:
            sevens.append(i)
        elif 'right' in i_connect and 'up' in i_connect:
            ls.append(i)
        elif 'right' in i_connect and 'down' in i_connect:
            fs.append(i)
        elif 'right' in i_connect and 'left' in i_connect:
            dashes.append(i)
        elif 'up' in i_connect and 'down' in i_connect:
            Is.append(i)
        else:
            tmp_empty.append(i)
    if len(empty) == len(tmp_empty):
        cont = False
    empty = tmp_empty

cost = 0
for i in Is:
    cost += 2 * (1 + i[0] * 1000 + i[1])
for i in dashes:
    cost += 3 * (1 + i[0] * 1000 + i[1])
for i in fs:
    cost += 5 * (1 + i[0] * 1000 + i[1])
for i in sevens:
    cost += 7 * (1 + i[0] * 1000 + i[1])
for i in ls:
    cost += 11 * (1 + i[0] * 1000 + i[1])
for i in js:
    cost += 13 * (1 + i[0] * 1000 + i[1])
print('1st part answer: ' + str(cost))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

for y in range(0, 141):
    row = ''
    for x in range(0, 141):
        if (x, y) in empty:
            row += '.'
        elif (x, y) in Is:
            row += '|'
        elif (x, y) in sevens:
            row += '7'
        elif (x, y) in dashes:
            row += '-'
        elif (x, y) in js:
            row += 'J'
        elif (x, y) in ls:
            row += 'L'
        elif (x, y) in fs:
            row += 'F'
        elif (x, y) in obstruction:
            row += '#'
    print(row)
start_time = time.time()
print('2nd part answer: ' + str())
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
