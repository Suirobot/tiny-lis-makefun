import os
from bisect import bisect_left

src = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
dst = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
name = os.listdir(src)[0]
numbers = iter(map(int, open(os.path.join(src, name)).read().split()))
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
open(os.path.join(dst, name[:-3] + '.out'), 'w').write('\n'.join(answers) + '\n')
