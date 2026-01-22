class EBook:
    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
        self.current_page = 0
        self.is_open = False

    def open_book(self):
        if not self.is_open:
            self.is_open = True
            print(f"Książka '{self.title}' została otwarta.")
        else:
            print(f"Książka '{self.title}' jest już otwarta.")

    def close_book(self):
        if self.is_open:
            self.is_open = False
            print(f"Książka '{self.title}' została zamknięta.")
        else:
            print(f"Książka '{self.title}' jest już zamknięta.")

    def next_page(self):
        if self.is_open:
            if self.current_page < self.num_pages:
                self.current_page += 1
            else:
                print("Jesteś już na ostatniej stronie.")
        else:
            print("Nie można przejść do następnej strony. Książka jest zamknięta.")

    def previous_page(self):
        if self.is_open:
            if self.current_page > 1:
                self.current_page -= 1
            else:
                print("Jesteś już na pierwszej stronie.")
        else:
            print("Nie można przejść do poprzedniej strony. Książka jest zamknięta.")

    def read_pages(self, pages):
        if self.is_open:
            for _ in range(pages):
                self.next_page()
        else:
            print("Nie można czytać. Książka jest zamknięta.")

    def display_status(self):
        print(f"Tytuł: {self.title}")
        print(f"Autor: {self.author}")
        print(f"Liczba stron: {self.num_pages}")
        print(f"Aktualna strona: {self.current_page}")
        print(f"Status: {'otwarta' if self.is_open else 'zamknięta'}\n")