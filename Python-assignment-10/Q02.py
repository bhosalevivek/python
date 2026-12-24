def SumNaturalNo(x):
    Sum = 0
    for i in range(1, x + 1):
        Sum = Sum + i
    return Sum

def main():
    num = int(input("Enter Number : "))
    Total = SumNaturalNo(num)
    print("The sum of the first", num, "natural numbers is:", Total)

if __name__ == "__main__":
    main()
