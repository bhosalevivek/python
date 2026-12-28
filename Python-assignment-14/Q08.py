def main():
    a = int(input("Enter a first number : "))
    b = int(input("Enter a second number : "))

    addition = lambda x, y : x + y

    total = addition(a, b)

    print(f"The addition of {a} + {b} = {total}")

if __name__ == "__main__":
    main()
