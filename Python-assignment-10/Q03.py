def FactorialNo(value):
    fact = 1
    for i in range(1, value + 1):
        fact = fact * i
    return fact

def main():
    num = int(input("Enter Number : "))
    Result = FactorialNo(num)
    print("The factorial number of", num, "is:", Result)

if __name__ == "__main__":
    main()
