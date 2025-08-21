'''6. Write a program in python to create a function to swap the values of two
integer numbers.
Test Data :
Enter a number: 5
Enter another number: 6
Expected Output :
Now the 1st number is : 6 , and the 2nd number is : 5'''
def swap_numbers():
    # Input two integers from the user
    print("----Enter two numbers to swap----")
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    
    # Swap the values
    num1, num2 = num2, num1
    #Input the swapped values
    print(f"Numbers before swapping: 1st number = {num1}, 2nd number = {num2}")
    print("----Swapping the numbers...----")
    # Output the swapped values
    print(f"Now the 1st number is : {num1} , and the 2nd number is : {num2}")

# Call the function to execute the swap
swap_numbers()