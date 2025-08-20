import time

def sumofn(n):
    start = time.time()
    the_sum = 0

    for i in range(1, n+1):
        the_sum = the_sum + i
    end = time.time()
    return (the_sum, end - start)

for j in range(10):
    print('Sum is %d requiered %.10f seconds' % sumofn(10000000))