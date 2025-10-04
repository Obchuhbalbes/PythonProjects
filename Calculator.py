while True:
    first = int(input("1 num: "))
    second = int(input("2 num: "))
    action = input("* / + / - / : ")
    if action == ":":
        print(first / second)
    elif action == "+":
        print(first + second)
    elif action == "-":
        print(first - second)
    elif action == "*":
        print(first * second)
else:
    print("WRONG ACTION! TRY AGAIN")