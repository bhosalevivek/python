def PrintEven(x):
    for i in range(1, x+1):
        if (i % 2 == 0):
            print (i)    

def main():
    num = int(input("Enter number : "))
    PrintEven(num)

if __name__ == "__main__":
    main()
