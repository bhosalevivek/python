# Diff between print() & return
# Example for print()
# display result on the screen but not send the value back to the function caller
def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)


# Example for return
def add_return(a, b):
    return a + b

new_result = add_return(11, 12)
print(new_result)
