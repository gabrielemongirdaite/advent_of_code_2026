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
seed = "abcde"
password_start = 60
password_length = 8


print(int(-1+math.sqrt(1+8*100000000000060))/2)


print('2nd part answer: ' + seed[password_start - 1:password_start - 1 + password_length])
print("--- %s seconds for 2nd part---" % (time.time() - start_time))
