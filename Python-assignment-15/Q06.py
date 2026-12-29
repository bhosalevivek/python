from functools import reduce

minNum = lambda *args : min(args)

def main():
    nums = []
    size = int(input("Ennter a number : "))

    for no in range(size):
        values = int(input(f"Enter a value for element {no + 1} : "))
        nums.append(values)

    Data = reduce(minNum, nums)

    print(Data)

if __name__ == "__main__":
    main()
