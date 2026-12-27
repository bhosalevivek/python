def main():
    No1 = int(input("Enter a first number : "))
    No2 = int(input("Enter a second number : "))

    Max_Value = lambda No1, No2 : No1 if No1 > No2 else No2

    result = Max_Value(No1, No2)

    print(f"{result} is maximum number from {No1} and {No2}")
    

if __name__ == "__main__":
    main()
