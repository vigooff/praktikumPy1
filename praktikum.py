# 1. Variabel dan Tipe Data
int_var = 10
float_var = 3.14
str_var = "Halo Python"
list_var = [1, 2, 3]

print("Tipe data int_var:", type(int_var))
print("Tipe data float_var:", type(float_var))
print("Tipe data str_var:", type(str_var))
print("Tipe data list_var:", type(list_var))

# 2. List dan Manipulasi
belanja = ["beras", "minyak", "telur"]
belanja.append("gula")
belanja.append("kopi")
print("\nDaftar belanja:")
for item in belanja:
	print("-", item)

# 3. Dictionary
harga = {
	"beras": 12000,
	"minyak": 17000,
	"telur": 24000,
	"gula": 15000,
	"kopi": 20000,
    "daimen ff": 5000
}
total_harga = sum(harga.values())
print("\nTotal harga semua belanjaan:", total_harga)

# 4. Fungsi
import math
def hitung_lingkaran(r):
	luas = math.pi * r ** 2
	keliling = 2 * math.pi * r
	return luas, keliling

# Contoh penggunaan fungsi
jari_jari = 7
luas, keliling = hitung_lingkaran(jari_jari)
print(f"\nLuas lingkaran (r={jari_jari}): {luas:.2f}")
print(f"Keliling lingkaran (r={jari_jari}): {keliling:.2f}")

# 5. Percabangan
usia = int(input("\nMasukkan usia Anda: "))
if 0 <= usia <= 13:
	print("Bocil")
elif 14 <= usia <= 24:
	print("Gen Z")
elif 25 <= usia <= 49:
	print("Milenial")
elif usia > 50:
	print("Sepuh")
else:
	print("Usia tidak valid")
