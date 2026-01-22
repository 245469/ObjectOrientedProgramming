class BankAccount:
    def __init__(self, account_number):
        self.account_number = account_number
        self.balance = 0.0  # początkowe saldo

    def deposit(self, amount):
        """Wpłaca kwotę na konto"""
        if amount > 0:
            self.balance += amount
        else:
            print("Kwota wpłaty musi być większa od 0.")

    def withdraw(self, amount):
        """Wypłaca kwotę z konta jeśli jest wystarczające saldo"""
        if amount > self.balance:
            print("Brak wystarczających środków na koncie")
        else:
            self.balance -= amount

    def display_account(self):
        """Wyświetla numer konta i saldo w formacie bankowym"""
        print(f"Numer konta: {self.account_number}")
        print(f"Saldo: {self.balance:.2f} PLN\n")