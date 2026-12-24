def ChkGreater(a, b):
    if a > b :
        print("Number", a, "is greater than", b)
    elif b > a :
        print("Number", b, "is greater than", a)
    else :
        print("Both the numbers are equal")

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    result = ChkGreater(No1, No2)
    return result

if __name__ == "__main__":
    main()