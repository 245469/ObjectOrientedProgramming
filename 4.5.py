from termometr import Thermometer

if __name__ == "__main__":
    # Utworzenie termometru
    my_thermometer = Thermometer()

    # Włączenie termometru
    my_thermometer.turn_on()

    # Pomiar temperatury
    my_thermometer.measure_temperature()

    # Wyświetlenie temperatury
    my_thermometer.display_temperature()

    # Wyłączenie termometru
    my_thermometer.turn_off()