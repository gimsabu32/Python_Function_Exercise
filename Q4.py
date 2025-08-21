'''4. Write a program in python to create a function to input a string and count
number of spaces are in the string.
Test Data :
Please input a string : This is a test string.
Expected Output :
"This is a test string." contains 4 spaces'''
def space_count():
    input_string = input("Please input a string: ") 
    count = 0
    for space in input_string:
        if space == ' ':
            count += 1
    print(f'"{input_string}" contains {count} spaces')
    return count


# Call the function to execute
space_count()