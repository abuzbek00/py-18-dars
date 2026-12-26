class Kitob:
    def __init__(self, nomi, muallifi):
        self.nomi = nomi
        self.muallifi = muallifi

    def __str__(self):
        return self.nomi


class Oquvchi:
    def __init__(self, ism, familiya, sinfi):
        self.ism = ism
        self.familiya = familiya
        self.sinfi = sinfi
        self.olgan_kitob = None

    def kitob_olish(self, kitob):
        self.olgan_kitob = kitob

    def natija_chop_etish(self):
        if self.olgan_kitob:
            print(f"{self.ism} {self.familiya} - {self.sinfi} sinf - Olgan kitobi: {self.olgan_kitob}")
        else:
            print(f"{self.ism} {self.familiya} - {self.sinfi} sinf - Hali kitob olmagan")


kitob1 = Kitob("Sehrli qalam", "Noma'lum muallif")
kitob2 = Kitob("Zamonamiz qahramonlari", "Noma'lum muallif")
kitob3 = Kitob("Bahor nafasida", "Noma'lum muallif")

oquvchi1 = Oquvchi("Ali", "Karimov", "7A")
oquvchi2 = Oquvchi("Malika", "Saidova", "8B")
oquvchi3 = Oquvchi("Javohir", "Abdullayev", "9A")

oquvchi1.kitob_olish(kitob1)
oquvchi2.kitob_olish(kitob2)
oquvchi3.kitob_olish(kitob3)

oquvchilar = [oquvchi1, oquvchi2, oquvchi3]
for oquvchi in oquvchilar:
    oquvchi.natija_chop_etish()