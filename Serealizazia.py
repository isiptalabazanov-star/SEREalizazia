import pickle


class Person:
    def __init__(self, name):
        self._name = name

    def show_role(self):
        print("Я человек")


class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.books = []

    def show_role(self):
        print("Роль: Пользователь")


class Librarian(Person):
    def show_role(self):
        print("Роль: Библиотекарь")


class Book:
    def __init__(self, title, author, status):
        self.title = title
        self.author = author
        self.status = status


# ---------- ЗАГРУЗКА ДАННЫХ ----------
def load_data():
    try:
        with open("library.pkl", "rb") as file:
            data = pickle.load(file)
            return data["books"], data["users"]
    except:
        return [], []


def save_data(books, users):
    data = {
        "books": books,
        "users": users
    }
    with open("library.pkl", "wb") as file:
        pickle.dump(data, file)


def librarian_menu(books, users):
    while True:
        print("\n1 — Добавить книгу")
        print("2 — Удалить книгу")
        print("3 — Список книг")
        print("0 — Выход")

        choice = input("Выбор: ")

        if choice == "1":
            title = input("Название: ")
            author = input("Автор: ")
            books.append(Book(title, author, "available"))
            print("Книга добавлена")

        elif choice == "2":
            title = input("Название книги: ")
            for book in books:
                if book.title == title:
                    books.remove(book)
                    print("Книга удалена")
                    break

        elif choice == "3":
            for book in books:
                print(book.title, "-", book.status)

        elif choice == "0":
            break


def user_menu(user, books):
    while True:
        print("\n1 — Посмотреть книги")
        print("2 — Взять книгу")
        print("3 — Вернуть книгу")
        print("4 — Мои книги")
        print("0 — Выход")

        choice = input("Выбор: ")

        if choice == "1":
            for book in books:
                print(book.title, "-", book.status)

        elif choice == "2":
            title = input("Название книги: ")
            for book in books:
                if book.title == title:
                    if book.status == "available":
                        book.status = "issued"
                        user.books.append(book.title)
                        print("Книга выдана")
                    else:
                        print("Книга уже выдана")

        elif choice == "3":
            title = input("Название книги: ")
            if title in user.books:
                user.books.remove(title)
                for book in books:
                    if book.title == title:
                        book.status = "available"
                print("Книга возвращена")

        elif choice == "4":
            for b in user.books:
                print(b)

        elif choice == "0":
            break


books = []
users = []

print("1 — Библиотекарь")
print("2 — Пользователь")
role = input("Выберите роль: ")

if role == "1":
    librarian = Librarian("Admin")
    librarian.show_role()
    librarian_menu(books, users)

elif role == "2":
    name = input("Введите имя: ")
    current_user = None

    for user in users:
        if user._name == name:
            current_user = user

    if current_user is None:
        current_user = User(name)
        users.append(current_user)

    current_user.show_role()
    user_menu(current_user, books)

save_data(books, users)
print("Данные сохранены")