import loginLib

print("Program starting.")

def useroption():
    options = input("User options:\n1 - View profile\n2 - Change password\n0 - Logout\nYour choice: ")
    return options

def usermenu(username):
    user_main = useroption()
    if user_main == "1":
        profile = loginLib.viewProfile(username)
        print("Profile ID", profile[0], "-", profile[1] + "\n")
        usermenu(username)
    elif user_main == "2":
        new_password = input("Insert new password: ")
        loginLib.change_password(username, new_password)
        print("Password changed!\n")
        usermenu(username)
    elif user_main == "0":
        print("Logging out...\n")
    else:
        print("Unknown option!\n")
        usermenu(username)

def option():
    options = input("Options:\n1 - Login\n2 - Register\n0 - Exit\nYour choice: ")
    return options

def main():
    user_option = option()
    if user_option == "1":
        username = input("Insert username: ")
        password = input("Insert password: ")
        if loginLib.login(username, password) == True:
            print("Authentication successful!\n")
            usermenu(username)
        else:
            print("Authentication failed!\n")
        main()
    elif user_option == "2":
        username = input("Insert username: ")
        password = input("Insert password: ")
        loginLib.register(username, password)
        print("User registration completed!\n")
        main()
    elif user_option == "0":
        print("Exiting program.\n\nProgram ending.")
    else:
        print("Unknown option!\n")
        main()

main()