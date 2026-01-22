from ebook import EBook

if __name__ == "__main__":
    # Tworzenie książki
    my_book = EBook("Python dla każdego", "Jan Kowalski", 100)

    # Otwarcie książki
    my_book.open_book()

    # Wyświetlenie statusu książki
    my_book.display_status()

    # Czytanie kilku stron
    my_book.read_pages(5)

    # Wyświetlenie statusu książki
    my_book.display_status()

    # Zamknięcie książki
    my_book.close_book()

    # Próba czytania, gdy książka jest zamknięta
    my_book.read_pages(3)