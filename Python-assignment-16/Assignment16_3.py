def add(a, b):
    return a + b

def main():
    num1 = int(input("Enter a first number : "))
    num2 = int(input("Enter a second number : "))

    result = add(num1, num2)

    print(f"Addition of {num1} & {num2} is {result}") 

if __name__ == "__main__":
    main()
