'''10. Write a program in python to create a function to calculate the sum of
the individual digits of a given number.
Test Data :
Enter a number: 1234
Expected Output :
The sum of the digits of the number 1234 is : 10'''
def sum_of_digits():
    number = input("Enter a number to find the sum of its digits: ")
    total = 0
    for digit in number:
        total += int(digit)
    print(f"The sum of the digits of the number {number} is : {total}")


# Call the function to execute
sum_of_digits()