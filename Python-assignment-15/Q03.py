odd_nums = lambda x : x % 2 != 0

def main():
    nums = []
    size = int(input("Enter a numbers : "))

    for no in range(size):
        values = int(input(f"Enter a value for element {no+1} : "))
        nums.append(values)

    Data = list(filter(odd_nums, nums))

    print(Data)
    

if __name__ == "__main__":
    main()
