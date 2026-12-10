while True:
    letters = input("Input three letter separated by spaces: ").lower().split()
    if letters == ["a", "b", "c"]:
        print("Bingo")
    elif letters == ["x", "x", "x"]:
        raise SystemExit(0)
