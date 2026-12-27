def main():
    a = int(input("Enter a first number : "))
    b = int(input("Enter a second number : "))

    Min_Value = lambda No1, No2: No1 if No1 < No2 else No2

    Result = Min_Value(a, b)

    print(f"{Result} is minimum number from {a} and {b}")

if __name__ == "__main__":
    main()
