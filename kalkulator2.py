import math

print("=== KALKULATOR SEDERHANA ===")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")
print("5. Sin")
print("6. Cos")
print("7. Tan")

pilihan = input("Pilih nomor: ")

if pilihan == "1":
    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))
    print("Hasil =", a + b)

elif pilihan == "2":
    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))
    print("Hasil =", a - b)

elif pilihan == "3":
    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))
    print("Hasil =", a * b)

elif pilihan == "4":
    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))
    if b != 0:
        print("Hasil =", a / b)
    else:
        print("Tidak bisa dibagi nol")

elif pilihan == "5":
    sudut = float(input("Masukkan sudut: "))
    print("Sin =", math.sin(math.radians(sudut)))

elif pilihan == "6":
    sudut = float(input("Masukkan sudut: "))
    print("Cos =", math.cos(math.radians(sudut)))

elif pilihan == "7":
    sudut = float(input("Masukkan sudut: "))
    print("Tan =", math.tan(math.radians(sudut)))

else:
    print("Pilihan tidak tersedia")