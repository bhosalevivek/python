str_len = lambda s : len(s) > 5

def main():
    fruits = []
    items = int(input("Enter item count to store : "))

    for x in range(items):
        fruit_name = input(f"Enter your fruit name {x + 1} : ")
        fruits.append(fruit_name)

    data = list(filter(str_len, fruits))

    print("Fruits which has more than 5 letters are :")
    print(data)

if __name__ == "__main__":
    main()
