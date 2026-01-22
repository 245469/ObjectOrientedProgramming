class Phone:
    def __init__(self, brand, battery_level, is_on):
        # stany (attributes)
        self.brand = brand
        self.battery_level = battery_level  # w procentach
        self.is_on = is_on                  # True / False

    # zachowania (methods)
    def turn_on(self):
        self.is_on = True
        print(f"{self.brand} is now ON.")

    def charge(self, amount):
        self.battery_level += amount
        if self.battery_level > 100:
            self.battery_level = 100
        print(f"Battery charged to {self.battery_level}%.")

    def make_call(self, number):
        if self.is_on and self.battery_level > 0:
            print(f"Calling {number}...")
            self.battery_level -= 5
        else:
            print("Cannot make call. Phone is off or battery is empty.")


if __name__ == "__main__":
    # tworzenie obiektu smartfona
    my_phone = Phone("iPhone", 50, False)

    # wywoływanie metod
    my_phone.turn_on()
    my_phone.charge(30)
    my_phone.make_call("123-456-789")

    # wyświetlenie właściwości obiektu
    print("\nCurrent phone status:")
    print(f"Brand: {my_phone.brand}")
    print(f"Battery Level: {my_phone.battery_level}%")
    print(f"Is On: {my_phone.is_on}")