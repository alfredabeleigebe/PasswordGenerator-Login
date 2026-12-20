import random
import string

def password_gen():
    num = 0
    password = []
    while num < 5:
        random_num = random.randint(0, 9)
        random_int = random.choice(string.ascii_letters)
        random_punctuation = random.choice("!@#$%")
        merge = str(random_num) + random_int + random_punctuation
        password.append(merge)
        num += 1 
    p_word = "".join(password)
    # joins the list into a string
    print(f"This is your generated password: {p_word}")
    return p_word  

def login(saved_name, saved_pass):
    number = 0
    while number < 3:
        print("WELCOME TO LOGIN PAGE")
        entered_name = input("Enter your username: ")
        entered_pass = input("Enter your password: ")
        if entered_name == saved_name and entered_pass == saved_pass:
            print(f"Welcome, {saved_name}! Login successful!")
            break
        else:
            number += 1
            if number < 3:
                print(f"Incorrect credentials. You have {3 - number} attempts left.")
            else:
                print("You have exceeded the maximum number of attempts. Please try again later.")
                break

user_name = input("Input your username?: ")
user_input = input("Click 1 to generate a password or click 2 to input a custom password: ")

if user_input == "1":
    p_word = password_gen()
    login(user_name, p_word)
elif user_input == "2":
    user_word = input(f"Hello {user_name} please enter your password: ")
    login(user_name, user_word)
else:
    print("Invalid Input")


