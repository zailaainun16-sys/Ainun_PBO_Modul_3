# 1. Class Parent
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"{self.nama} - Gaji Pokok: {self.gaji_pokok}"


# 2. Child Class Manager
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):
        total = self.gaji_pokok + self.tunjangan
        return f"{self.nama} (Manager) - Total Gaji: {total}"


# 3. Child Class Programmer
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):
        total = self.gaji_pokok + self.bonus
        return f"{self.nama} (Programmer) - Total Gaji: {total}"


# 4. Composition: Class Departemen
class Departemen:
    def __init__(self, nama_dept):
        self.nama_dept = nama_dept
        self.karyawan_list = []   # list of objects

    def tambah_karyawan(self, karyawan):
        self.karyawan_list.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Daftar Karyawan Departemen {self.nama_dept} ===")
        for k in self.karyawan_list:
            print(k.info_gaji())


# 5. Instansiasi
# 2 Manager
m1 = Manager("Hasan", 7000000, 2000000)
m2 = Manager("Ainun", 8000000, 2500000)

# 2 Programmer
p1 = Programmer("Herdi", 6000000, 1500000)
p2 = Programmer("Anita", 6500000, 1800000)

# Buat departemen
dept = Departemen("Teknologi Informasi")

# Tambahkan semua karyawan
dept.tambah_karyawan(m1)
dept.tambah_karyawan(m2)
dept.tambah_karyawan(p1)
dept.tambah_karyawan(p2)

# Tampilkan info gaji seluruh karyawan
dept.tampilkan_karyawan()
