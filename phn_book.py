class PhoneBook:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, number):
        self.contacts[name] = number
        print(f"Contact {name} added.")

    def search_contact(self, name):
        if name in self.contacts:
            return f"{name}: {self.contacts[name]}"
        else:
            return f"Contact {name} not found."

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact {name} deleted.")
        else:
            print(f"Contact {name} not found.")

    def display_contacts(self):
        if not self.contacts:
            print("Phone book is empty.")
        else:
            for name, number in self.contacts.items():
                print(f"{name}: {number}")

my_phone_book = PhoneBook()
my_phone_book.add_contact("Alice", "123-456-7890")
my_phone_book.add_contact("Bob", "987-654-3210")
print(my_phone_book.search_contact("Alice"))
my_phone_book.display_contacts()
my_phone_book.delete_contact("Bob")
my_phone_book.display_contacts()