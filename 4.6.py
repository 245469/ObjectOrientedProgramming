from bank_account import BankAccount 

if __name__ == "__main__":
    # Utworzenie konta bankowego
    my_account = BankAccount("12 3456 5555 9090 1111 0000 7722")

    # Wyświetlenie początkowego salda
    my_account.display_account()

    # Wpłata 25,30 PLN
    my_account.deposit(25.30)

    # Wyświetlenie salda
    my_account.display_account()

    # Próba wypłaty 31,70 PLN
    my_account.withdraw(31.70)

    # Wyświetlenie salda
    my_account.display_account()

    # Wypłata 14 PLN
    my_account.withdraw(14)

    # Wyświetlenie salda
    my_account.display_account()