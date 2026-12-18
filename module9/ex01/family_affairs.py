#!/usr/bin/env python3
def find_the_redheads(fam):
    res = filter(lambda k: fam[k] == "red", fam.keys())
    return list(res)

i = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}
print(find_the_redheads(i))
