class Employee:
    def __init__(self, first_name, last_name, age, seniority):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.seniority = seniority

    def __str__(self):
        # Pierwsza litera imienia
        first_initial = self.first_name[0]
        # Tworzymy podstawowy tekst: nazwisko + pierwsza litera imienia + staż
        text = f"{self.last_name}{first_initial}{self.seniority}"
        # Jeśli pełnoletni, używamy wielkich liter
        if self.age >= 18:
            return text.upper()
        else:
            return text.lower()