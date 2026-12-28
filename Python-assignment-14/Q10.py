def main():
    a = int(input("Enter a first number : "))
    b = int(input("Enter a second number : "))
    c = int(input("Enter a third number : "))

    collect_numbers = lambda x, y, z : x if x > y and x > z else y if y > x and y > z else z

    chk_maximum_value = collect_numbers(a, b, c)

    print(f"From the given numbers {a}, {b} and {c}. The maximum value number is {chk_maximum_value}")

if __name__ == "__main__":
    main()
