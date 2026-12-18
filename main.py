
# Maktab-sardori-saylovi-
class Nomzod:
    def init(self, ism):
        self.ism = ism
        self.ovoz = 0

class Saylov:
    def init(self):
        self.nomzodlar = [Nomzod("Ali"), Nomzod("Vali")]
        self.saylovchilar = set()

    def ovoz_berish(self, ism, tanlov):
        if ism in self.saylovchilar:
            print("Siz ovoz bergansiz!")
            return

        if 1 <= tanlov <= 2:
            self.nomzodlar[tanlov-1].ovoz += 1
            self.saylovchilar.add(ism)
            print("Ovoz qabul qilindi!")

    def natija(self):
        with open("natija.txt", "w") as f:
            for n in self.nomzodlar:
                print(n.ism, n.ovoz)
                f.write(f"{n.ism}: {n.ovoz}\n")

s = Saylov()

while True:
    ism = input("Ismingiz (0-tugatish): ")
    if ism == "0":
        break

    print("1. Ali\n2. Vali")
    tanlov = int(input("Tanlang: "))
    s.ovoz_berish(ism, tanlov)

s.natija()
