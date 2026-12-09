import time
import math

seed = "fstqncjw"
password_start = 1630
password_length = 16

start_time = time.time()
ind = 0
while len(seed) <= password_start + password_length:
    str = seed[ind:ind + 1 + ind][::-1]
    seed += str
    ind += 1
print('1st part answer: ' + seed[password_start - 1:password_start - 1 + password_length])
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
seed = "fstqncjw"
password_start = 1630
password_length = 16


def get_seed(n):
    if n < len(seed):
        return n
    else:
        step = math.ceil((-1 + math.sqrt(1 + 8 * (n - len(seed)))) / 2)
        ending_index = step * (step + 1) / 2 + len(seed)
        distance = step - (ending_index - n)
        return get_seed(2 * step - distance)


answer = ''
for i in range(1630 + 100000000000000, 1630 + 16 + 100000000000000):
    ind = get_seed(i)
    answer += seed[int(ind) - 1]

print('2nd part answer: ' + answer)
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
