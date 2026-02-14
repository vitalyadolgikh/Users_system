class User:
    def __init__ (self, username: str, age: int):  #Метод создает атрибуты класса и выводит ошибку, если атрибут введен неверно
        if age<0:
            raise ValueError("Error! Incorrect age entered")
        self.username=username
        self.age=age

    def greet(self):       # Метод выводит преветствие пользователя
        print (f"Hello, my username is {self.username}")
    
    def to_string(self):   # Метод возвращает строку для сохранения в файл
        return f"{self.username}, {self.age}"
    
    @staticmethod
    def from_string(data: str):    
        try:
            username, age = data.strip().split(",")

            age = int(age)

            return User(username, age)

        except ValueError as e:
            raise ValueError(f"Invalid user data: {data}") from e
