even_nums = lambda x : x % 2 == 0

def main():
    nums = []
    items = int(input("Enter item count to store : "))

    for no in range(items):
        elements = int(input(f"Enter a number for element {no + 1} : "))
        nums.append(elements)

    data = list(filter(even_nums, nums))

    print(f"count of even numbers from the list is {len(data)}")

if __name__ == "__main__":
    main()
