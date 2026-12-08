# main.py
# Простая программа для демонстрации работы с Git.
# Каждая функция добавляется отдельным коммитом.

def greet(name):
    """Возвращает приветствие для указанного имени."""
    if not name:
        return "Привет, незнакомец!"
    return f"Привет, {name}!"

def farewell(name):
    """Возвращает прощание для указанного имени."""
    return f"Пока, {name}!"

def ask_how_are_you(name):
    """Спрашивает, как дела у пользователя."""
    return f"Как дела, {name}?"

def greet_formal(name):
    """Официальное приветствие."""
    return f"Здравствуйте, уважаемый(ая) {name}!"    

if __name__ == "__main__":
    # Точка входа программы
    print(greet("Мир"))
    print(farewell("Мир"))
    print(ask_how_are_you("Мир"))
