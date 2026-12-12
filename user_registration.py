#Baig, Salma - First Function
import json

def user_registration(username, password, users, filename= "profiles.json"):
    """ 
        Summary: Takes in a username and password from the player and stores their information in the "users" dictionary.

        Args:
            username (str): The username chosen by the player
            password (str): The password chosen by the player
            users (dict): Dictionary containing user's registration information and their stats
            filename (str): Path to the JSON file where user profiles are stored

        Mutates:
            users(dict): Stores the new user profile including their: Username, Password, Score, Game Play, and Wins
            
        Side Effects:
            Creates a JSON file of user information
            Prints registration validation or error messages
    """
    while True:
        if len(username) < 4:
            print("Username must be at least 4 characters.")
            username = input("Enter a new username: ")

        else:
            username_taken = False

            for existing_username in users:
                if existing_username.lower() == username.lower():
                    username_taken = True
                    break

            if username_taken:
                print("Username is already taken.")
                username = input("Enter a new username: ")
            else:
                break

    while len(password) < 8:
        print("Password must be at least 8 characters.")
        password = input("Enter a new password: ")
        
    security_question = input("Create a security question: ")
    while not security_question.strip():
        print("You must enter a question.")
        security_question = input("Create a security question: ")

        
    security_answer = input("Enter your security answer: ")
    while not security_answer.strip():
        print("You must enter a security answer.")
        security_answer = input("Enter your security answer: ")

    users[username] = {
        "Password": password,
        "security_question": security_question,
        "security_answer": security_answer,
        "total_score": 0,
        "rounds_played": 0,
        "wins": 0
    }
    
    with open(filename, "w") as file:
        json.dump(users, file, indent=4)

    print("Account has been created!")

   

