from functools import reduce

product_of_elements = lambda a, b : a * b

def main():
    nums = []
    items = int(input("Enter item count to store : "))

    for no in range(items):
        elements = int(input(f"Enter a number for element {no + 1} : "))
        nums.append(elements)

    data = reduce(product_of_elements, nums)

    print(f"Product of all given numbers is {data}")

if __name__ == "__main__":
    main()
