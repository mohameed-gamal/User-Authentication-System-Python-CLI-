users = {}
logged_in = set()

def register():
    username = input("Enter username: ")
    if username in users:
        print("User already exists")
        return
    password = input("Enter password: ")
    users[username] = password
    print("Registration successful")

def login():
    username = input("Username: ")

    if username in logged_in:
        print("User already logged in")
        return

    if username not in users:
        print("User not found.")
        return

    password = input("Password: ")

    if users[username] != password:
        print("Wrong password.")
    else:
        logged_in.add(username)
        print("Login successful")

def logout():
    username = input("Username: ")

    if username in logged_in:
        logged_in.remove(username)
        print("Logout successful")
    else:
        print("Login first")

def main():
    while True:
        print("\n1. Register\n2. Login\n3. Logout\n4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            logout()
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid choice")

main()
