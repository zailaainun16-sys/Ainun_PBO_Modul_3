import math

# a. Class Bentuk
class Bentuk:
    def luas(self):
        return 0

# b. Class Persegi (override method luas)
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

# b. Class Lingkaran (override method luas)
class Lingkaran(Bentuk):
    def __init__(self, r):
        self.r = r

    def luas(self):
        return math.pi * self.r * self.r

# c. Demonstrasi polymorphism
bentuk_list = [
    Bentuk(),
    Persegi(5),
    Lingkaran(7)
]

for b in bentuk_list:
    print(f"Luas: {b.luas()}")