def main():
    no_value = int(input("Check a number : "))

    chk_odd = lambda x : x % 2 != 0

    result = chk_odd(no_value)

    print(f"The number {no_value} is {result}")

if __name__ == "__main__":
    main()
