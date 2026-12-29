squareOfNumbers = lambda x : x * x

def main():
    nums = []
    size =int(input("Enter numbers: "))

    for no in range(size):
        value = int(input(f"Enter value for element {no+1} : "))
        nums.append(value)
    
    Data = list(map(squareOfNumbers, nums))

    print(Data)


if __name__ == "__main__":
    main()
