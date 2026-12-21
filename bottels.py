def bottles(n):
    if n == 0:
        return "No more bottles of water"
    if n == 1:
        return "1 bottle of water"
    return f"{n} bottles of water"


for n in range(99, 0, -1):
    print(f"{bottles(n)} on the wall!")
    print(f"{bottles(n)}!")
    print("Take one down")
    print("And pass it around")
    print(f"{bottles(n - 1)} on the wall!")
    if n > 1:
        print()
