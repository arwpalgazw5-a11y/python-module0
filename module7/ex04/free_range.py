#!/usr/bin/env python3
import sys

if len(sys.argv) != 3:
    print("none")
else:
    e = int(sys.argv[1])
    i = int(sys.argv[2])
    if e >= i:
        print("none")
    else:
        num = list(range(e, i + 1))
        print(num)