def main():
    value = int(input("Enter a number : "))

    chk_even_odd = lambda x : x % 2 == 0

    result = chk_even_odd(value)

    print(f"Number {value} is {result}")

if __name__ == "__main__":
    main()
