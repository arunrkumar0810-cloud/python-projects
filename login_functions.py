def login_check(username, password, user_info):
    if username != user_info['username']:
        return "Incorrect username"

    elif password != user_info['password']:
        return "Incorrect password"

    else:
        return "Welcome to TechPanda"


def reset_password(username, new_password, confirm_password, user_info):
    if username != user_info['username']:
        return "Incorrect username"

    elif new_password != confirm_password:
        return "Passwords do not match"

    else:
        user_info['password'] = new_password
        return "Password reset successfully"