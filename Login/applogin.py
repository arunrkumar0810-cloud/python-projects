import login_functions as log

user_info = {
    "username": "",
    "password": ""
}

def signup(username, password):
    return log.signup(username, password, user_info)


def login(username, password):
    return log.login_check(username, password, user_info)


def reset(username, new_password, confirm_password):
    return log.reset_password(username, new_password, confirm_password, user_info)


def main():
    while True:
        print("TechPanda Login Page")
        print('-' * 30)

        print("1. Login")
        print("2. Signup")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            print('-' * 30)
            print("Login page")

            username = input("Enter your username: ")
            password = input("Enter your password: ")

            result = login(username, password)
            print(result)

            if result == "Welcome to TechPanda":
                break

            elif result == "Incorrect password":
             choice_1 = input("Do you want to reset your password? (yes/no): ").lower()

            if choice_1 == 'yes' or choice_1 == 'y':
                print('-' * 30)
                print("Reset Password")

                username = input("Enter your username: ")
                new_password = input("Enter new password: ")
                confirm_password = input("Confirm new password: ")

                print(reset(username, new_password, confirm_password))
                print('-' * 30)

            elif choice_1 == 'no' or choice_1 == 'n':
                print("Returning to login page...")

            else:
                print("Invalid choice")

        elif choice == '2':
            print('-' * 30)
            print("Signup page")

            username = input("Enter your username: ")
            password = input("Enter your password: ")

            print(signup(username, password))

        elif choice == '3':
            print("Thank you for using TechPanda. Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
 main()