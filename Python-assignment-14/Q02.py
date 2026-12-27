CubeOf = lambda No : No ** 3

def main():
    No = int(input("Enter a number : "))
    Result = CubeOf(No)
    print(f"Cube of {No} is {Result}")

if __name__ == "__main__":
    main()