import random

class Thermometer:
    def __init__(self):
        self.is_on = False
        self.temperature = None

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print("Termometr włączony.")
        else:
            print("Termometr jest już włączony.")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print("Termometr wyłączony.")
        else:
            print("Termometr jest już wyłączony.")

    def measure_temperature(self):
        if self.is_on:
            # Generowanie losowej temperatury w zakresie 34.0 - 42.0 z dokładnością 0.1
            self.temperature = round(random.uniform(34.0, 42.0), 1)
        else:
            print("Nie można zmierzyć temperatury. Termometr jest wyłączony.")

    def display_temperature(self):
        if self.temperature is not None:
            message = f"Temperatura: {self.temperature}C"
            if self.temperature >= 41.0:
                message += " CRITICAL TEMPERATURE!!"
            elif self.temperature >= 37.0:
                message += " (gorączka)"
            print(message)
        else:
            print("Nie zmierzono jeszcze temperatury.")