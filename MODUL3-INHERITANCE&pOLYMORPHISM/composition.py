# a. Class Penulis
class Penulis:
    def __init__(self, nama):
        self.nama = nama


# b. Class Buku yang memiliki Penulis (composition)
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis   # objek Penulis menjadi bagian dari Buku

    # c. Demonstrasikan pengaksesan data penulis dari objek buku
    def info(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"


# Instansiasi object
pen = Penulis("Tere Liye")
buku = Buku("Rembulan Tenggelam di Wajahmu", pen)

# Output
print(buku.info())
