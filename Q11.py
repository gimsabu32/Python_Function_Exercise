'''11. Write a program in python to create a recursive function to find the
factorial of a given number.
Test Data :
Enter a number: 5
Expected Output :
The factorial of 5! is 120'''
def recursive_factorial():
    num = int(input("Enter the number to find its factorial: "))
    
    def factorial(n):
        if n == 0 or n == 1: 
            return 1 
        else:
            return n * factorial(n - 1) 
    
    result = factorial(num)
    print(f"The factorial of {num}! is {result}")

# Call the function to execute
recursive_factorial()