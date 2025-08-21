'''9. Write a program in python to create a function to check whether a
number is prime or not.
Test Data :
Input a number : 31'''
def prime_number():
    num = int(input("Input a number to check if it is prime: "))
    if num > 1:
        for i in range(2, int(num**0.5) + 1):# the (num**0.5) + 1 is used to check divisibility only up to the square root of num
            if (num % i) == 0: #the % means modulus operator, which gives the remainder of the division for example 10 % 3 = 1. And in this case, if the remainder is 0, it means num is divisible by i
                print(num, f"is not a prime number because it can be divided not only by 1 and itself, but also by {i}.")
                print(f"For example if you divide {num} by {i}, the result is {num // i}, which is an integer.")
                break
        else:
            print(num, f"is a prime number because it is only divisible by 1 and itself.") 
            print(f"For example if you divide {num} by 1, the result is {num}, and if you divide {num} by {num}, the result is 1."), print(f"But it cannot be divided evenly by any other number. Like if you divide {num} by 2, the result is {num / 2}, which is not an integer.")
    elif num == 1:  
        print(num, "is neither prime nor composite because it has only one positive divisor, which is itself.")
    else:
        print(num, "is not a prime number because prime numbers are defined as natural numbers greater than 1 that have no positive divisors other than 1 and themselves. Negative numbers and zero do not meet this criterion.")

# Call the function to execute
prime_number()
