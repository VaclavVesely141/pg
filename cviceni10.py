class Auto:
    def __init__(self, spz, znacka, spotreba, kapacita, palivo=0, najeto=0):
        self.spz = spz
        self.znacka = znacka
        self.spotreba = spotreba  # litrů na 100 km
        self.kapacita = kapacita
        self.palivo = min(palivo, kapacita)
        self.najeto = najeto

    def __str__(self):
        return f"SPZ: {self.spz}, značka: {self.znacka}, spotřeba: {self.spotreba} l/100 km, kapacita nádrže: {self.kapacita} l, palivo: {self.palivo} l, najeto: {self.najeto} km"
	
    def natankuj(self, litry):
        if litry < 0:
            raise ValueError("Počet litrů nesmí být záporný.")
        if self.palivo + litry > self.kapacita:
            raise ValueError("Nádrž nemá dostatečnou kapacitu.")

        natankovano = min(litry, self.kapacita - self.palivo)
        self.palivo += natankovano
        return natankovano

    def dojezd(self):
        if self.spotreba <= 0:
            raise ValueError("Spotřeba musí být kladná.")
        return self.palivo / self.spotreba * 100

    def jed(self, km):
        if km < 0:
            raise ValueError("Vzdálenost nesmí být záporná.")
        if km > self.dojezd():
            raise ValueError("Auto nemá dost paliva.")
        self.palivo -= km * self.spotreba / 100
        self.najeto += km

class garaz:
    def __init__(self, auta, nazev):
        self.auta = auta
        self.nazev = nazev

    def __str__(self):
        return f"Garaz {self.nazev} ma {len(self.auta)} aut."

    def pridej_auto(self, auto):
        self.auta.append(auto)

    def najdi_auto(self, spz):
        for auto in self.auta:
            if auto.spz == spz:
                return auto
        return None

    def potrebuji_palivo(self):
        return [auto for auto in self.auta if auto.palivo == 0]

if __name__ == "__main__":
    auto1 = Auto("1A2 3456", "Škoda", 5.5, 50, 10, 10000)
    auto2 = Auto("2B3 4567", "Toyota", 6.0, 55, 30, 20000)
    auto3 = Auto("3C4 5678", "Ford", 7.0, 60, 40, 30000)
    auto4 = Auto("4D5 6789", "Honda", 8.0, 65, 50, 40000)
    #print(auto1)
    #natankovano = auto1.natankuj(20)
    #print(f"Natankováno: {natankovano} l")
    #print(auto1)
    #dojezd = auto1.dojezd()
    #print(f"Dojezd: {dojezd:.2f} km")
    #auto1.jed(200)
    #print(auto1)
    garaz1 = garaz([auto1], "Garaz A")
    garaz1.pridej_auto(auto2)
    garaz1.pridej_auto(auto3)
    garaz1.pridej_auto(auto4)
    print(garaz1)
    print(najdi_auto := garaz1.najdi_auto("4D5 6789"))
    for auto in garaz1.potrebuji_palivo():
        print(auto)
