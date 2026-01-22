class Contact:
    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    def display_contact(self):
        """Wyświetla informacje o kontakcie"""
        print(f"Imię i nazwisko: {self.name}, Email: {self.email}, Telefon: {self.phone}")