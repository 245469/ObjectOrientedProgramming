from tv import TV

def main():
    my_tv = TV()
    print("Create TV set")
    my_tv.show_status()

    print("\nTurn TV on")
    my_tv.turn_on()
    my_tv.show_status()

    # ustawienie kanałów
    channels_list = ["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "HBO"]
    my_tv.set_channels(channels_list)
    print("\nSet TV channels")
    my_tv.show_channels()

    # zmiana kanału
    print("\nSet channel to 4")
    my_tv.set_channel(4)
    my_tv.show_status()

    # testowanie głośności
    print("\nAdjusting volume:")
    for _ in range(5):
        my_tv.volume_up()
        my_tv.show_status()
    
    for _ in range(3):
        my_tv.volume_down()
        my_tv.show_status()

    # wyłączenie TV
    print("\nTurn TV off")
    my_tv.turn_off()
    my_tv.show_status()

if __name__ == "__main__":
    main()