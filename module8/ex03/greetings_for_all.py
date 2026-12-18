#!/usr/bin/env python3

def i(name="noble stranger"):
    if not isinstance(name, str):
        print("Error! It was not a name.")
    else:
        print(f"Hello, {name}.")

i("Alexandra")
i("Wil")
i()
i(42)