from user import User
from storage import load_users, save_user, delete_user


def show_menu():
    print("""
        1. Add user
        2. Show users
        3. Delete user
        4. Greet user
        5. Exit
        """)

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":

        username = input("Username: ")
        if not username:
            print("The username is entered incorrectly")
            continue
        try:
            age = int(input("Enter age: "))
            if age < 0:
                print("Age cannot be negative")
                continue
        except ValueError:
            print("The age is entered incorrectly")
            continue
        
        
        try:
            user = User(username, age)   
            save_user(user)
            print("User successfully added!") #пользователь успешно создан
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print("Unexpected error occurred.")
            print(f"Details: {e}")

    elif choice == "2":
        try:
            users = load_users()
            if not users:
                print("No users found")
            else:
                for user in users:
                    print(f"Username: {user.username}, {user.age}")

        except Exception as e:
            print("Unexpected error occurred.")
            print(f"Details: {e}")

    elif choice == "3":
        username = input("Username: ")
        if not username:
            print("The username is entered incorrectly")
            continue
        try:
            delete_user(username)
            print("User deleted successfully.")
        except Exception as e:
            print("Unexpected error occurred.")
            print(f"Details: {e}")

    elif choice == "4":
        username = input("Username: ")
        if not username:
            print("The username is entered incorrectly")
            continue

        try:
            users = load_users()
            found = False
            for user in users: 
                if username == user.username:
                    user.greet()
                    found = True
                    break
            if found == False:
                print("user not found")
        except Exception as e:
            print("Unexpected error occurred.")
            print(f"Details: {e}")
            
    elif choice == "5":
        print("Goodbye!")
        break
        

        
