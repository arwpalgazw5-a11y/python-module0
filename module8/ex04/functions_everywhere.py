#!/usr/bin/env python3
import sys
def shrink(i):
    print(i[:8])

def enlarge(i):
    while len(i) < 8:
        i = i + "Z"
    print(i)

if len(sys.argv) == 1:
    print("none")
else:
  for w in sys.argv[1:]:
      if len(w) > 8:
         shrink(w)
      elif len(w) < 8:
         enlarge(w)
      else:
         print(w)
