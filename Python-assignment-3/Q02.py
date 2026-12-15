# Function without parameter
def Welcome_Msg():
    print("Welcome to the Marvellous world!")

Welcome_Msg()

#Function with parameters
def Stundent_info(sub1, sub2):
    Total_marks = 0
    Total_marks = sub1 + sub2
    return Total_marks

def new_student():
    name = input("Enter student name : ")
    mark1 = int(input("Enter subject 1 marks : "))
    mark2 = int(input("Enter subject 2 marks : "))

   
    result = mark1 + mark2

    print("Hello ", name, ", You got ", mark1, " marks in subject 1, and ", mark2, ", marks in subject 2.")
    print("Total Marks get :", result)

if __name__ == "__main__":
    new_student()
