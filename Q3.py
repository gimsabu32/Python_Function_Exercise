'''3. Write a program in python to create a function for the sum of two
numbers.
Test Data :
Enter a number: 15
Enter another number: 16
Expected Output :
The sum of two numbers is : 31'''
def sum_of_two_numbers():
    try:
        num1 = int(input("Enter a number: "))
        num2 = int(input("Enter another number: "))
        total = num1 + num2
        print(f"The sum of two numbers is : {total}")
    except ValueError:
        print("Please enter valid numbers.")

# Call the function to execute
sum_of_two_numbers()