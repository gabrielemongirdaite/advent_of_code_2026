import time


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    instructions = []
    for i in lines:
        instructions.append((i[0], int(i[1:])))
    return instructions


start_time = time.time()

g1 = read_file('input_day1.txt')
print('1st part answer: ' + str())
print("--- %s seconds for 1st part---" % (time.time() - start_time))


start_time = time.time()

print('2nd part answer: ' + str())
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
