class C:
    def __init__(self, sectors):
        self.sectors = sectors
    
    def m1(self, s, n): # s-litera sektora, n-liczba kibiców
        self.sectors[s] = n  # jeśli s istnieje, nadpisuje wartość, jeśli nie – tworzy nowy wpis

    def m2(self, s):
        total = 0 # sumowanie kibiców w sektorach 
        for sector in s:
            if sector in self.sectors:
                total += self.sectors[sector]
        return total
    
if __name__ == "__main__":
    # Tworzymy stadion z początkowymi sektorami i liczbą kibiców
    stadium = C({"B":1500, "C":4000, "D":1500, "E":8000})

    # Zmieniamy liczbę kibiców w sektorze C
    stadium.m1("C", 2475)

    # Dodajemy nowy sektor E z 50 kibicami
    stadium.m1("A", 5836)

    # Sumujemy kibiców w sektorach C i D
    print("Suma kibiców w sektorach CD:", stadium.m2("CD"))

    # Sumujemy kibiców w sektorach C, A i G (G nie istnieje)
    print("Suma kibiców w sektorach CAG:", stadium.m2("CAG"))