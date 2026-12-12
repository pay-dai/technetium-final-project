#Baig, Salma - Second Function
def user_authentication(username, password, users, max_attempts=3):
    """Authenticate a user using their password or security question.
        Args:
            username (str): The username created by the user
            password (str): The password created by the user
            users (dict): Dictionary containing registered user data 
            max_attempts (int): Maximum number of login attempts

        Returns:
            str: The registered username if login is successful
            None: If the player exceeds the maximum number of login attempts

        Side Effects:
            Prompts the player to re-enter their login information if authentication is unsuccessful
            Prompts the player to answer their security question if they enter "forgot password"
            Prints authentication messages and the remaining number of attempts
    """

    usernames = {
        name.lower(): name for name in users
    }

    attempts = 0

    while attempts < max_attempts:

        if username.lower() in usernames:
            username = usernames[username.lower()]

            if users[username]["Password"] == password:
                print("Login successful!")
                return username

            elif password.lower().strip() == "forgot password":
                if "security_question" in users[username] and "security_answer" in users[username]:
                    print(users[username]["security_question"])
                    answer = input("Enter your security answer: ")

                    if answer.lower().strip() == users[username]["security_answer"].lower().strip():
                        print("Login successful!")
                        return username

        attempts += 1
        print("Incorrect username, password, or security answer.")

        if attempts < max_attempts:
            print(f"You have {max_attempts - attempts} attempts remaining.")
            print("If you forgot your password, type 'forgot password'.")

            username = input("Enter username: ")
            password = input("Enter password: ")

    print("Login Failed.")
    return None
