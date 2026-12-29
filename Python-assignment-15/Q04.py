from functools import reduce

addition = lambda a, b : a + b

def main():
    nums = []
    size = int(input("Enter numbers: "))

    for no in range(size):
        values = int(input(f"Enter a value for element {no+1} : "))
        nums.append(values)

    Data = reduce(addition, nums)

    print(Data)


if __name__ == "__main__":
    main()
