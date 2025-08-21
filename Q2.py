'''2. Write a program in python to create a user defined function with
parameters.
Test Data :
Please input a name : John
Expected Output :
Welcome friend John !
Have a nice day!'''
def welcome_user():
    name = input("Please input a name: ")                     
    print(f"Welcome friend {name}!")
    print("Have a nice day!") 
    return      

welcome_user()