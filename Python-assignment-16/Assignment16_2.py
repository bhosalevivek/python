def ChkNum(x):
    if x % 2 == 0:
        print(f"{x} is an Even number.")
    else:
        print(f"{x} is an Odd number.")

def main():
    num = int(input("Enter a Number : "))
    ChkNum(num)

if __name__ == "__main__":
    main()
