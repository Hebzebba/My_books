#!/opt/homebrew/bin/python3.11
num_values = input("Enter some numbers")
splitted_values = num_values.split(" ")
int_values = [int(x) for x in splitted_values]
print(max(int_values))