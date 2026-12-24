def cube(a):
    cube = a ** 3
    return cube

def main():
    num = int(input("Enter number here : "))
    result = cube(num)
    print(num, "cube is ", result)

if __name__ == "__main__":
    main()
