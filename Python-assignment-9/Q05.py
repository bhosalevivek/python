def CheckDivisible(x):
    if((x % 3 == 0) and (x % 5 == 0)):
        print(x, "is divisible by 3 and 5")
    elif(x % 3 == 0) and (x % 5 != 0):
        print(x, "is divisible by 3 but not by 5")
    elif(x % 3 != 0) and (x % 5 == 0):
        print(x, "is divisible by 5 but not by 3")
    else :
        print(x, "is not divisible by 3 and 5")

def main():
    num = int(input("Enter number : "))
    result = CheckDivisible(num)

if __name__ == "__main__":
    main()
