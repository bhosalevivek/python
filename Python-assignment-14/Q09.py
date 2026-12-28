def main():
    a = int(input("Enter a first number : "))
    b = int(input("Enter a second number : "))

    multiplication = lambda x,y : x * y

    result = multiplication(a, b)

    print(f"The multiplication of {a} X {b} = {result}")

if __name__ == "__main__":
    main()
