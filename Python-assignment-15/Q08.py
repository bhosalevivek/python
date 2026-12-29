chk_divisible = lambda x : x % 3 == 0 and x % 5 == 0

def main():
    nums = []
    items = int(input("Enter item count to store : "))

    for i in range(items):
        num_list = int(input(f"Enter a number for element {i + 1} : "))
        nums.append(num_list)

    data = list(filter(chk_divisible, nums))

    print(f"{data} number(s) divisible by 3 & 5")

if __name__ == "__main__":
    main()
