from contact import Contact

class Contact_List:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact):
        """Dodaje kontakt do listy"""
        self.contacts.append(contact)

    def display_contacts(self):
        """Wyświetla wszystkie kontakty"""
        if not self.contacts:
            print("Lista kontaktów jest pusta.")
        else:
            print("Lista kontaktów w telefonie:")
            for contact in self.contacts:
                contact.display_contact()