class avtomobil:
    def __init__(self, nomi, rangi, narxi, yili, moduli):
        self.nomi = nomi
        self.rangi = rangi
        self.narxi = narxi
        self.yili = yili
        self.moduli = moduli

    def info(self):
        return f"Nomi: {self.nomi}, Rangi: {self.rangi}, Narxi: {self.narxi}, Yili: {self.yili}, moduli: {self.moduli}"

avtomobilim = avtomobil("cls 63", "qora","304 000 $","2027","Mercedes-Benz")
print(avtomobilim.info())