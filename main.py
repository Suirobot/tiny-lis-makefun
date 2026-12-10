import os
from bisect import bisect_left

name = os.listdir('/input')[0]
numbers = iter(map(int, open('/input/' + name).read().split()))
answers = []
for _ in range(next(numbers)):
    tails = []
    for _ in range(next(numbers)):
        x = next(numbers)
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    answers.append(str(len(tails)))
open('/output/' + name[:-3] + '.out', 'w').write('\n'.join(answers) + '\n')
