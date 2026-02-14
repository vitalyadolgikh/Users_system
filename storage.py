from user import User
from datetime import datetime


def load_users():

    users=[]
    try: 
        with open("users.txt", "r", encoding="utf-8") as file:
            for line in file:
                try:
                    parts = line.strip().split(",")
                    if len(parts) == 2:
                        username=parts[0]
                        age=int(parts[1])
                        user_obj=User(username, age)
                        users.append(user_obj)
                    else:
                        raise ValueError("Invalid format")
                    
                except Exception as e:
                    log_error(f"Error in line '{line.strip()}': {e}")
                    # with open("errors.log", "a") as log_file:
                    #     log_file.write(f"{e}\n")
                    print(f"Error {e} in line {line.strip()}")

    except FileNotFoundError:
        return []
    return users

def save_user(user: User):
    if not isinstance(user, User):
        raise TypeError("Expected object of type User")
    
    users = load_users()

    for user_in_list in users:
        if user_in_list.username == user.username:
            raise ValueError("User with this username already exists")
        
    try:
        with open("users.txt", "a", encoding="utf-8") as file_users:
            file_users.write(user.to_string() + "\n")
    except Exception as e:
        with open("errors.log", "a", encoding="utf-8") as file_errors:
            file_errors.write(f"Error saving user {user.username}: {e}" + "\n")
        raise

def delete_user(username: str):
    users = load_users()         
    
    flag=True
    for user_in_list in users:
        if user_in_list.username == username:
            flag=False
            break

    if flag==True:             #Если нужного элемента в списке нет, выводим ошибку
        raise ValueError("User not found")
    
    new_users = [user for user in users if user.username != username]   #создаем новый список пользователей, без пользователя который нужно удалить
    with open("users.txt", "w", encoding="utf-8") as file:
        for user in new_users:
            file.write(user.to_string() + "\n")
    
def log_error(message: str) -> None:
   
    try:
        with open("errors.log", "a", encoding="utf-8") as file:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{current_time} {message}\n")

    except Exception as e:
        # Если даже логирование сломалось — просто выводим в консоль
        print("Logging failed:", e)



    
