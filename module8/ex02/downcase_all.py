#!/usr/bin/env python3
import sys
def i(e):
    return e.lower()

if len(sys.argv) == 1:
    print("none")
else:
    for t in sys.argv[1:]:
        print(i(t))
