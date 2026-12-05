import time


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    ids = []
    for i in lines:
        button = i.split(' ')
        ids.extend(button)
    return ids


def button_operation(button, current_value):
    cv = current_value
    if len(button) == 3:
        if cv != 0:
            cv_new = int(str(cv) + button[1:2])
            if cv_new < 10000:
                cv = cv_new
        else:
            cv = int(button[1:2])
    elif "*" in button:
        cv_new = cv * int(button[2:3])
        if cv_new < 10000:
            cv = cv_new
    elif "/" in button:
        cv = cv // int(button[2:3])
    elif "->" in button:
        fr = button[1:2]
        to = button[4:5]
        cv_new = str(cv).replace(fr, to)
        cv = int(cv_new)
    elif 'oct' in button:
        cv_new = int(oct(cv)[2:])
        if cv_new < 10000:
            cv = cv_new
    elif 'bksp' in button:
        if cv >= 10:
            cv = int(str(cv)[:-1])
        else:
            cv = 0
    return cv


start_time = time.time()
buttons = read_file('input_day5.txt')
all_numbers = [0]
current_numbers = [0]
for i in range(1, 4):
    tmp = []
    for b in buttons:
        for j in current_numbers:
            v = button_operation(b, j)
            if v not in all_numbers:
                tmp.append(v)
    current_numbers = tmp
    all_numbers.extend(tmp)
result = 0
for k in set(all_numbers):
    result += k
all_numbers.sort()
print('1st part answer: ' + str(result))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
all_numbers = [0]
current_numbers = [0]
prev_result = 0
for i in range(1, 20):
    tmp = []
    for b in buttons:
        for j in current_numbers:
            v = button_operation(b, j)
            if v not in all_numbers:
                tmp.append(v)
    current_numbers = tmp
    all_numbers.extend(tmp)
    result2 = 0
    for k in set(all_numbers):
        result2 += k
    if prev_result == result2:
        break
    else:
        prev_result = result2

print('2nd part answer: ' + str(result2))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
