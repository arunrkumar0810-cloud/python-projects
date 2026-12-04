import login_functions as log

user_info = {
    "username": "arun",
    "password": "1234"
}


def login(username, password):
    return log.login_check(
        username, password, user_info
    )


def reset(username, new_password, confirm_password):
    return log.reset_password(
        username, new_password, confirm_password, user_info
    )


def main():
    while True:
        print("TechPanda Login Page")
        print('-' * 30)

        username = input("Enter your username: ")
        password = input("Enter your password: ")

        result = login(username, password)
        print(result)

        if result == "Welcome to TechPanda":
            break

        elif result == "Incorrect password":
            choice = input("Do you want to reset your password? (yes/no): ").lower()

            if choice == 'yes' or choice == 'y':
                print('-' * 30)
                print("Reset Password")

                username = input("Enter your username: ")
                new_password = input("Enter new password: ")
                confirm_password = input("Confirm new password: ")

                print(reset(username, new_password, confirm_password))
                print('-' * 30)

            elif choice == 'no' or choice == 'n':
                print("Thank you for visiting TechPanda")
                break

            else:
                print("Invalid choice")


if __name__ == "__main__":
    main()