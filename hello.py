# Project: Git & GitHub Workshop Assignment
# Author: Zain ul Abideen
# Description: A simple interactive script demonstrating input, functions, and greetings.

def get_user_info():
    print("=== Welcome to the Git & GitHub Workshop ===")
    
    # Getting input from the user
    name = input("Please enter your name: ").strip()
    age = input("Please enter your age: ").strip()
    
    return name, age

def main():
    # Call function to get user details
    name, age = get_user_info()
    
    # Custom greeting based on input
    if name:
        print(f"\nHello, {name}! It is great to have you here.")
        print(f"I see you are {age} years old and learning version control.")
    else:
        print("\nHello, Guest! Please make sure to provide a valid name next time.")

if __name__ == "__main__":
    main()