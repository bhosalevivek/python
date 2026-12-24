def Area(Radius, PI = 3.14):
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    value = float(input("Enter a number : "))
    Ans = Area(value)
    print(Ans)

if __name__ == "__main__":
    main()