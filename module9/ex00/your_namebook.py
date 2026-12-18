#!/usr/bin/env python3
def array_of_names(people):
    nam = []
    for first, last in people.items():
        nam.append(first.capitalize() + " " + last.capitalize())
    return nam

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier",
}
print(array_of_names(persons))