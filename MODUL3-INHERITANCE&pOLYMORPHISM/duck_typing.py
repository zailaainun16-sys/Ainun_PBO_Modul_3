# a. Dua class berbeda dengan method nyalakan()

class Laptop:
    def nyalakan(self):
        return "Laptop dinyalakan..."

class Smartphone:
    def nyalakan(self):
        return "Smartphone dinyalakan..."


# b. Fungsi duck typing
def tes_nyala(obj):
    print(obj.nyalakan())


# c. Demonstrasi duck typing
l = Laptop()
s = Smartphone()

tes_nyala(l)
tes_nyala(s)
