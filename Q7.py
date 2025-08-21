'''7. Write a program in python to create a function to calculate the result of
raising an integer number to another.
Test Data :
Input Base number: 3
Input the Exponent : 2
Expected Output :
So, the number 3 ^ (to the power) 2 = 9'''
def power():
    base = int(input("Input Base number: "))
    exponent = int(input("Input the Exponent: "))
    result = base ** exponent
    print(f"So, the number {base} ^ (to the power) {exponent} = {result}")

# Call the function to execute
power()
