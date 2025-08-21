'''8. Write a program in python to create a function to display the n number
Fibonacci sequence.
Test Data :
Input number of Fibonacci Series : 5
Expected Output :
The Fibonacci series of 5 numbers is :
0 1 1 2 3'''
def fibonacci():
    Fibonacci_series = []
    try:
        n = int(input("Input number of Fibonacci Series: "))
        if n <= 0:
            print("Please enter a positive integer.") 
            return
        elif n == 1:
            Fibonacci_series.append(0) # If n is 1, only the first Fibonacci number is needed
        else:
            a, b = 0, 1 # Starting values for Fibonacci sequence
            Fibonacci_series.append(a) 
            Fibonacci_series.append(b)
            for _ in range(2, n):
                a, b = b, a + b 
                Fibonacci_series.append(b)

        print("The Fibonacci series of", n, "numbers is:")
        print(' '.join(map(str, Fibonacci_series))) # Converting list to string for display
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

# Call the function to execute
fibonacci()