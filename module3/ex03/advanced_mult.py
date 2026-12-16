tabl = 0
while tabl <= 10:
   print(f"Table of {tabl}:", end=" ")
   i = 0
   while i <= 10:
        print(f"{i * tabl}", end=" ")
        i += 1
   print()
   tabl += 1
