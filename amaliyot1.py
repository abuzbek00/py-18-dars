class telefon:
    def __init__(self, rang, model, narx):
        self.rang = rang
        self.model = model
        self.narx = narx

    def info(self):
        return f"Rang: {self.rang}, Model: {self.model}, Narx: {self.narx}"

telefonim = telefon("Qizil", "Iphone 12", 1500)
print(telefonim.info())