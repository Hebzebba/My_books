def my_new_program():
    print("Hi every one")
    print("Welcome to my class")


def greeting(firstname, lastname):
    print(f"Hi {firstname} {lastname}")
    print("Welcome to my class")

# greeting("Kofi", "Mensah")
# greeting("Mustapher", "Adams")


def check_username(username):
    if len(username) < 3:
        print("Invalid user name. User name must be at least 3 characters")
    else:
        print("Valid user name")


# check_username("Seth")
# check_username("Se")


"""
Write a python function to check if an integer is an even number or odd

what is the diff b/n if elif and else statement

books:
Learning python by Merk Luter 5th edition
Programming python by the same author above
"""

def check_is_even_or_odd(num):
    if num % 2 == 0:
        print("Is even number")
    else:
        print("Is odd number")

# check_is_even_or_odd(2)
# check_is_even_or_odd(3)


def more_greetings(name):
    return f"Hi {name}"


if __name__ == "__main__":
    greetings = more_greetings("Adams")
    print(greetings)