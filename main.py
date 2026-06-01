# password strength checker

import re

# password strength checekr condition
# min 8 char, digits, uppercase , lowercase , and special char

def check_password_strength(password):
    if len(password) < 8: #checking length of password
        return "Weak Password, must be at least 8 chars"
    
    if not any(char.isdigit()for char in password):
        return "Weak Password, must contain a digit"
    
    if not any(char.isupper()for char in password):
        return "Weak Password, must contain a Upper case letter"
    
    if not any (char.islower()for char in password):
        return "Weak Password, must contain a Lower case letter"
    
    if not re.search (r'[!@#$%^&*?]' , password):
        return "Medium Password , must contain a special character"
    
    return "Strong : Your Password is secured!"

def password_checker():
    print("Welcome to the password strength Checker")

    while True:
        password = input("Enter your password(or type 'exit' to quit): ")

        if password.lower() == 'exit':
            print("Thankyou for using this tool")
            break

        result = check_password_strength(password)
        print(result)
    

    
#Run the tool
if __name__ == "__main__":
    password_checker()
    
    
    

    
    
