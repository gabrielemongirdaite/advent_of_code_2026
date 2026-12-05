import time


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    return lines


def instruction(barcode):
    letters = []
    for i in barcode:
        if i != '?' and i not in letters:
            letters.append(i)
    dif_letters = len(letters)
    if dif_letters == 0:
        return 1
    for i in range(dif_letters, len(barcode) + 1):
        dct = {}
        for k in range(0, i):
            dct[k] = []
        for ind, j in enumerate(barcode):
            if j != '?' and j not in dct[ind % i]:
                dct[ind % i].append(j)
        right_length = 1
        for k in dct:
            if len(dct[k]) > 1:
                right_length *= 0
        if right_length == 1:
            return i


start_time = time.time()
barcodes = read_file('input_day4.txt')
result = 0
for i in barcodes:
    result += instruction(i)
print('1st part answer: ' + str(result))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
barcode = ''
for i in barcodes:
    barcode += i
print('2nd part answer: ' + str(instruction(barcode)))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
