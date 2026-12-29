even_nums = lambda x : x % 2 == 0

def main():
    nums = []
    size = int(input("Enter numbers : "))

    for no in range(size):
        value = int(input(f"Enter a value for element {no+1} : "))
        nums.append(value)

    Data = list(filter(even_nums, nums))

    print(Data)
    

if __name__ == "__main__":
    main()
