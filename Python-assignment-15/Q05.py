from functools import reduce

maxNum = lambda *args : max(args)

def main():
    nums = []
    size = int(input("Enter a number : "))

    for no in range(size):
        values = int(input(f"Enter a value for element {no+1} : "))
        nums.append(values)

    Data = reduce(maxNum, nums)

    print(Data)

if __name__ == "__main__":
    main()
