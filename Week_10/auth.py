import bcrypt




if __name__ == "__main__":
    # Quick test of the hashing functions
    while True:
        choice = input("Register (r) or log in (l)? ")
        if choice.lower() == "r":
            username = input("Username: ")
            password = input("Password: ")
            break   
