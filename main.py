hitung = input("Masukkan perhitungan (contoh: 1 * 8): ")

bil1, opr, bil2 = hitung.split()

bil1 = int(bil1)
bil2 = int(bil2)

if opr == "+":
    hasil = bil1 + bil2
elif opr == "-":
    hasil = bil1 - bil2
elif opr == "*":
    hasil = bil1 * bil2
elif opr == "/":
    hasil = bil1 / bil2
elif opr == "%":
    hasil = bil1 % bil2
else:
    hasil = "Operator tidak valid!"

print("Hasil:", hasil)