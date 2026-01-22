from statistics import Statistics

if __name__ == "__main__":
    # Tworzymy obiekt statystyki
    stats = Statistics()

    # Dodajemy liczby: 12, 37, 6, 9, 17
    numbers_to_add = [12, 37, 6, 9, 17]
    for num in numbers_to_add:
        stats.add_number(num)

    # Wyświetlamy wszystkie liczby
    stats.display_numbers()

    # Wyświetlamy statystyki
    stats.print_statistics()