"""
Assignment
1. Write a python program to loop over a list of (100) numbers and calculate the total sum and average of these numbers
2. Write a python program to iterate a list of (names) strings and for each of the strings in the list it should print a greeting.
3. Write a python program to calculate the product of all numbers from 1-15
4. Using a function and a for loop write a python program to convert temperate from ferhierit to degree celcius
"""

# 1
# Define a list of 100 numbers
numbers = [i for i in range(1, 101)]

# Initialize variables to store the sum and count of numbers
total_sum = 0
count = 0

# Loop over the numbers to calculate the sum and count
for num in numbers:
    total_sum += num
    count += 1

# Calculate the average
average = total_sum / count

# Print the total sum and average
print("Total Sum:", total_sum)
print("Average:", average)


# 2
def list_of_names():
    # Define a list of names
    names = ["Alice", "Bob", "Charlie", "David", "Emily"]

    # Iterate over each name in the list
    for name in names:
        # Print a greeting for each name
        print("Hello, " + name + "! Welcome!")

# 3
def product():
    # Initialize the product to 1
    product = 1

    # Loop from 1 to 15 and multiply each number with the product
    for i in range(1, 16):
        product *= i

    # Print the final product
    print("The product of all numbers from 1 to 15 is:", product)


# 4
def fahrenheit_to_celsius(fahrenheit):
    """
    Function to convert temperature from Fahrenheit to Celsius.
    """
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius

# List of Fahrenheit temperatures
fahrenheit_temperatures = [32, 50, 68, 86, 104]

# Iterate over each Fahrenheit temperature and convert it to Celsius
for fahrenheit in fahrenheit_temperatures:
    celsius = fahrenheit_to_celsius(fahrenheit)
    print(f"{fahrenheit} degrees Fahrenheit is {celsius:.2f} degrees Celsius.")
