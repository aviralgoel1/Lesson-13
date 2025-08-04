import math
while True:
    x=int(input("Enter angle:" ))
    op=input("do you want to find sin, cos, or tan?")
    if op == "sin":
        print(math.sin(x))
    elif op == "cos":
        print(math.cos(x))
    elif op == "tan":
        print(math.tan(x))
