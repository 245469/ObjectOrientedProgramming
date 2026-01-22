class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number(self, number):
        """Dodaje liczbę do zbioru"""
        self.numbers.append(number)

    def display_numbers(self):
        """Wyświetla wszystkie liczby oddzielone spacją"""
        print("Liczby:", " ".join(str(n) for n in self.numbers))

    def max_number(self):
        """Zwraca największą liczbę"""
        if self.numbers:
            return max(self.numbers)
        return None

    def min_number(self):
        """Zwraca najmniejszą liczbę"""
        if self.numbers:
            return min(self.numbers)
        return None

    def mean(self):
        """Oblicza średnią arytmetyczną liczb"""
        if self.numbers:
            return sum(self.numbers) / len(self.numbers)
        return None

    def median(self):
        """Oblicza medianę liczb"""
        if not self.numbers:
            return None
        sorted_numbers = sorted(self.numbers)
        n = len(sorted_numbers)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
        else:
            return sorted_numbers[mid]

    def print_statistics(self):
        """Wyświetla wszystkie podstawowe statystyki"""
        print(f"Minimum: {self.min_number()}")
        print(f"Maksimum: {self.max_number()}")
        print(f"Średnia arytmetyczna: {self.mean():.2f}")
        print(f"Mediana: {self.median()}")