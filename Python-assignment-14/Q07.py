def main():
    no_value = int(input("Enter a number : "))

    chk_divisble = lambda x : x % 5 == 0

    result = chk_divisble(no_value)

    print(f"The number {no_value} is divisible by 5 is '{result}'")

if __name__ == "__main__":
    main()
