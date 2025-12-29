# Class Parent
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur}"

# Class Child
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama}, Umur: {self.umur}, NIM: {self.nim}"


# --- INPUT USER ---
nama = input("Masukkan nama mahasiswa: ")
umur = int(input("Masukkan umur mahasiswa: "))
nim = input("Masukkan NIM mahasiswa: ")

# Instansiasi
m = Mahasiswa(nama, umur, nim)

# Output
print("\n=== DATA MAHASISWA ===")
print(m.info())